"""Decode the HPO annotation file's tab-separated rows into the table the
graph declares.

phenotype.hpoa is a tab-separated file whose leading ``#`` lines are its own
file-level header (description, version, tracker, HPO version) and whose next
line names its twelve columns; every remaining line is one annotation row.
The planner emits one no-input step per asset table whose layout marks this
format; the executor skips the comment lines, reads the file's own header row,
checks it against the declared columns, and projects the declared columns by
position. It decodes and preserves: every annotation row passes through with
the file's own empty cells, and it fails on any row whose field count differs
from the header or on any header mismatch. It never filters, joins or repairs.
"""

import os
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
from ekatlas.kernel.service.internal.types import (
    type_to_document,
    type_to_dto,
)

#: The asset layout format this adapter decodes; the shipped readers skip it.
HPOA_TSV_FORMAT = "hpoa-tsv"

HPOA_TSV_KIND = InstructionKind("hpoa_tsv", "duckdb")


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the HPO annotation instruction field {key!r} must be a "
            "non-empty string"
        )
    return value


class HpoaTsvPlanner:
    """Plan one no-input step per HPO annotation member the graph reads."""

    component_id = "hpoa_tsv"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != HPOA_TSV_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the HPO annotation asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    f"disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"hpoa_tsv.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(HPOA_TSV_KIND, {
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


class HpoaTsvExecutor:
    """Decode one annotation file into the table its relation declares."""

    kinds = (HPOA_TSV_KIND,)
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
                    "an HPO annotation instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "an HPO annotation column declaration must be an "
                        "object"
                    )
                names.append(_text(column, "name"))
            if not os.path.exists(location):
                raise FileNotFoundError(
                    f"the HPO annotation file '{location}' is absent"
                )
            location_sql = location.replace("'", "''")
            base = (
                "WITH raw AS (\n"
                f"    SELECT column0 AS line FROM read_csv('{location_sql}', "
                "header=False, sep=E'\\x01', quote='', escape='', "
                "all_varchar=True)\n"
                "),\n"
                "non_comment AS (\n"
                "    SELECT line, row_number() OVER () AS n\n"
                "    FROM raw WHERE line NOT LIKE '#%'\n"
                "),\n"
                "header AS (\n"
                "    SELECT string_split(line, chr(9)) AS names\n"
                "    FROM non_comment WHERE n = 1\n"
                "),\n"
                "data AS (\n"
                "    SELECT string_split(line, chr(9)) AS fields\n"
                "    FROM non_comment WHERE n > 1\n"
                ")"
            )
            header_rows = service.relations.query(
                f"{base} SELECT names FROM header",
            ).fetchall()
            stated_header = (
                header_rows[0][0] if header_rows else "no header row"
            )
            if not header_rows or header_rows[0][0] != names:
                raise RuntimeError(
                    f"the HPO annotation file '{location}' states the header "
                    f"{stated_header!r}; the declaration reads {names!r}; the "
                    f"file's own header names the columns"
                )
            malformed_row = service.relations.query(
                f"{base} SELECT count(*) FROM data "
                f"WHERE len(fields) != {len(names)}",
            ).fetchone()
            malformed = malformed_row[0] if malformed_row else 0
            if malformed:
                raise RuntimeError(
                    f"the HPO annotation file '{location}' states "
                    f"{malformed} row(s) whose field count differs from its "
                    f"header's {len(names)} columns; the decoder fails on "
                    f"any mismatch instead of repairing"
                )
            projection = ", ".join(
                f'fields[{index + 1}] AS "{name}"'
                for index, name in enumerate(names)
            )
            view = service.relations.view(
                relation,
                f"{base} SELECT {projection} FROM data",
            )
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "HPOA_TSV_FORMAT",
    "HPOA_TSV_KIND",
    "HpoaTsvExecutor",
    "HpoaTsvPlanner",
]