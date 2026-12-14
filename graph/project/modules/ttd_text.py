"""Decode the pinned TTD full-data text export into the table the graph
declares.

The TTD export is a semi-structured text file: a front-matter block (title
provenance and a column-label "Abbreviations" block restating the record
tags) delimited by two dash-only separator lines, then one record block per
drug — a ``TTDDRUID`` line stating the drug identifier, a ``DRUGNAME`` line
stating the drug name, and one ``INDICATI`` line per indication stating the
indication text, the ICD-11 entry and the clinical status. Header lines are
padded with trailing empty fields; blank lines separate blocks. The planner
emits one no-input step per asset table whose layout marks this format; the
executor decodes the record blocks after the front matter into one row per
indication line, mapping an empty value to absence. It decodes and preserves:
the drug context repeats per indication line as the file states it, the
ICD-11 entry keeps the file's own "ICD-11: " prefix, and an empty stated value
stays absent. It fails on any block without exactly one drug identifier and
one drug name, on any indication line stating a value count other than three,
and on any unrecognised line inside the record region; it never filters,
joins, flattens or reshapes.
"""

from collections.abc import Mapping, Sequence
from typing import Any

from ekatlas.distribution.interpreter.model.public import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import asset_tables
from ekatlas.kernel import (
    DisruptedExecutionContext,
    ExecutionContext,
    Instruction,
    InstructionKind,
    Output,
    PlanContext,
    Step,
    StepOutcome,
)

#: The asset layout format this adapter decodes; the shipped readers skip it.
TTD_TEXT_FORMAT = "ttd-text"

TTD_TEXT_KIND = InstructionKind("ttd_text", "duckdb")

_SEPARATORS = 2


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the TTD text instruction field {key!r} must be a non-empty "
            "string"
        )
    return value


def _optional_value(value: str) -> str | None:
    """The stripped value a line states, or None when it states none."""
    stripped = value.strip()
    return stripped or None


def _decode(location: str) -> list[dict[str, str | None]]:
    """Decode one TTD export into its stated indication rows."""
    with open(location, encoding="utf-8", newline="") as handle:
        lines = [line.rstrip("\r\n") for line in handle]
    separators = [
        index for index, line in enumerate(lines)
        if line and set(line) <= {"-"}
    ]
    if len(separators) < _SEPARATORS:
        raise ValueError(
            f"the TTD export at '{location}' states fewer than "
            f"{_SEPARATORS} dash-only separator lines delimiting its "
            f"front matter; the document and the decoder disagree"
        )
    rows: list[dict[str, str | None]] = []
    drug_id: str | None = None
    drug_name: str | None = None
    indication_count = 0
    for index, line in enumerate(lines[separators[_SEPARATORS - 1] + 1:],
                                    separators[_SEPARATORS - 1] + 2):
        if not line.strip():
            if drug_id is not None and indication_count == 0:
                raise ValueError(
                    f"the TTD export at '{location}' states a drug block "
                    f"for {drug_id!r} with no indication line"
                )
            continue
        parts = line.split("\t")
        tag = parts[0]
        if tag == "TTDDRUID":
            if drug_id is not None and indication_count == 0:
                raise ValueError(
                    f"the TTD export at '{location}' states a drug block "
                    f"for {drug_id!r} with no indication line"
                )
            drug_id = _optional_value(parts[1]) if len(parts) > 1 else None
            if drug_id is None:
                raise ValueError(
                    f"the TTD export at '{location}' line {index} states a "
                    f"TTDDRUID line with no drug identifier"
                )
            drug_name = None
            indication_count = 0
        elif tag == "DRUGNAME":
            if drug_id is None:
                raise ValueError(
                    f"the TTD export at '{location}' line {index} states a "
                    f"DRUGNAME line outside a drug block"
                )
            if drug_name is not None:
                raise ValueError(
                    f"the TTD export at '{location}' line {index} states a "
                    f"second DRUGNAME line for drug {drug_id!r}"
                )
            drug_name = (
                _optional_value(parts[1]) if len(parts) > 1 else None
            )
            if drug_name is None:
                raise ValueError(
                    f"the TTD export at '{location}' line {index} states a "
                    f"DRUGNAME line with no drug name"
                )
        elif tag == "INDICATI":
            if drug_id is None or drug_name is None:
                raise ValueError(
                    f"the TTD export at '{location}' line {index} states an "
                    f"INDICATI line without its drug block's identity"
                )
            if len(parts) != 4:
                raise ValueError(
                    f"the TTD export at '{location}' line {index} states an "
                    f"INDICATI line with {len(parts) - 1} value(s); the "
                    f"record rows state exactly three (indication, ICD-11, "
                    f"clinical status)"
                )
            rows.append({
                "ttd_drug_id": drug_id,
                "drug_name": drug_name,
                "indication": _optional_value(parts[1]),
                "icd11": _optional_value(parts[2]),
                "clinical_status": _optional_value(parts[3]),
            })
            indication_count += 1
        else:
            raise ValueError(
                f"the TTD export at '{location}' line {index} states an "
                f"unrecognised record line {tag!r} inside the record region"
            )
    if drug_id is not None and indication_count == 0:
        raise ValueError(
            f"the TTD export at '{location}' states a drug block for "
            f"{drug_id!r} with no indication line"
        )
    if not rows:
        raise ValueError(
            f"the TTD export at '{location}' states no indication rows"
        )
    return rows


def _render(value: Any) -> str:
    """One decoded value as the SQL literal its type states."""
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, int):
        return f"CAST({value} AS BIGINT)"
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    raise TypeError(f"cannot decode a value of type {type(value)!r}")


class TtdTextPlanner:
    """Plan one no-input step per TTD text export the graph reads."""

    component_id = "ttd_text"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != TTD_TEXT_FORMAT:
                continue
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"ttd_text.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(TTD_TEXT_KIND, {
                    "relation": table.relation,
                    "location": locator,
                    "columns": [column.name for column in table.columns],
                }),
            ))
        return tuple(steps)


class TtdTextExecutor:
    """Decode one TTD text export into the table its relation declares."""

    kinds = (TTD_TEXT_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        service = context.resources.get(DuckDbService)
        try:
            if isinstance(context, DisruptedExecutionContext):
                return skipped(context)
            payload = instruction_payload(instruction)
            relation = _text(payload, "relation")
            location = _text(payload, "location")
            columns = payload.get("columns")
            if not isinstance(columns, list) or not columns:
                raise ValueError(
                    "a TTD text instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            for column in columns:
                if isinstance(column, str):
                    names.append(column)
                elif isinstance(column, Mapping):
                    names.append(_text(column, "name"))
                else:
                    raise ValueError(
                        "a TTD text column declaration must be a name or "
                        "an object"
                    )
            rows = _decode(location)
            decoded = rows[0]
            for name in names:
                if name not in decoded:
                    raise ValueError(
                        f"the TTD decoder states no field {name!r}; the "
                        f"declaration and the document disagree"
                    )
            value_rows = ",\n".join(
                "(" + ", ".join(_render(row[name]) for name in names) + ")"
                for row in rows
            )
            aliased = ", ".join(
                '"' + name.replace('"', '""') + '"' for name in names
            )
            sql = f"SELECT * FROM (VALUES\n{value_rows}\n) AS t({aliased})"
            reference = service.relations.materialize(relation, sql)
            return succeeded(context, reference)
        finally:
            service.engine.finish_step()


__all__ = [
    "TTD_TEXT_FORMAT",
    "TTD_TEXT_KIND",
    "TtdTextExecutor",
    "TtdTextPlanner",
]
