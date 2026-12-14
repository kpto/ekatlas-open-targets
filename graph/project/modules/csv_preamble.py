"""Decode a metadata-preamble CSV download a project asset names.

The ClinGen gene-disease validity download is a quoted comma-separated file
whose first rows are file metadata (a title, a creation line and a source
webpage), then a row of ``+`` column separators, then the column header row,
then another separator row, then the data rows. The header row is the file's
own: its cells name the data columns. The planner emits one no-input step per
asset table whose layout marks this format; the executor locates the header row
by matching the declared column names, decodes the rows after it, and skips the
``+`` separator rows. The metadata preamble is not data and the executor does
not decode it into the table — the asset declares what the file's metadata says.
It fails when no row states the declared header; it never repairs or reshapes.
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
from ekatlas.distribution.service.internal.emission import canonical_sql_type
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
from ekatlas.kernel.model.internal.types.dto import UnitTypeDTO
from ekatlas.kernel.service.internal.types import (
    type_from_document,
    type_to_document,
    type_to_dto,
)

#: The asset layout format this adapter decodes; the shipped readers skip it.
CSV_PREAMBLE_FORMAT = "csv-preamble"

CSV_PREAMBLE_KIND = InstructionKind("csv_preamble", "duckdb")


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the CSV preamble instruction field {key!r} must be a non-empty string"
        )
    return value


def _sql_type(column: Mapping[str, Any]) -> str:
    document = column.get("logical_type")
    if not isinstance(document, dict):
        raise ValueError(
            f"the column {column.get('name')!r} declares no logical type"
        )
    logical = type_from_document(dict(document))
    if not isinstance(logical, UnitTypeDTO):
        raise ValueError(
            f"the CSV preamble decoder casts declared scalar columns only; "
            f"{column.get('name')!r} declares {document!r}"
        )
    return canonical_sql_type(logical.name)


def _literal(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


class CsvPreamblePlanner:
    """Plan one no-input step per preamble-CSV member the graph reads."""

    component_id = "csv_preamble"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != CSV_PREAMBLE_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the CSV preamble asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    f"disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"csv_preamble.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(CSV_PREAMBLE_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{member.lstrip('/')}",
                    "columns": [
                        {
                            "name": column.name,
                            "logical_type": type_to_document(
                                type_to_dto(column.logical_type),
                            ),
                        }
                        for column in table.columns
                    ],
                }),
            ))
        return tuple(steps)


class CsvPreambleExecutor:
    """Decode one preamble-CSV member into the table its relation declares."""

    kinds = (CSV_PREAMBLE_KIND,)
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
                    "a CSV preamble instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            sql_types: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "a CSV preamble column declaration must be an object"
                    )
                names.append(_text(column, "name"))
                sql_types.append(_sql_type(column))
            count = len(names)
            # The raw scan reads every row as text under positional names; the
            # file's own header row and its metadata rows share the column
            # count, so one scan serves the whole decode.
            raw_columns = "{" + ", ".join(
                f"'c{i}': 'VARCHAR'" for i in range(count)
            ) + "}"
            raw = (
                f"SELECT row_number() OVER () AS rn, "
                f"{', '.join(f'c{i}' for i in range(count))} "
                f"FROM read_csv('{location}', delim=',', header=false, "
                f"quote='\"', columns={raw_columns})"
            )
            header_where = " AND ".join(
                f"c{i} = {_literal(name)}" for i, name in enumerate(names)
            )
            found = service.relations.query(
                f"SELECT min(rn) FROM ({raw}) WHERE {header_where}",
            ).fetchall()
            header_rn = found[0][0] if found else None
            if header_rn is None:
                raise ValueError(
                    f"the CSV at '{location}' states no header row matching the "
                    f"declared columns {names!r}; the bytes and the declaration "
                    f"disagree"
                )
            projection = ", ".join(
                f"CAST(c{i} AS {sql_type}) AS {_identifier(name)}"
                for i, (name, sql_type) in enumerate(zip(names, sql_types))
            )
            # The rows after the header are the data; the '+' separator rows the
            # file states between the header and the data are layout, not rows.
            sql = (
                f"SELECT {projection} FROM ({raw}) "
                f"WHERE rn > {header_rn} "
                f"AND NOT regexp_matches(c0, '^\\++$')"
            )
            view = service.relations.view(relation, sql)
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "CSV_PREAMBLE_FORMAT",
    "CSV_PREAMBLE_KIND",
    "CsvPreambleExecutor",
    "CsvPreamblePlanner",
]
