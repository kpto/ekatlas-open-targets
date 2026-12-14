"""Decode the pinned AlphaMissense TSV members.

The files are gzipped, tab-separated text carrying four comment lines —
three licence lines and the column header — before their headerless data
rows. The planner emits one no-input step per asset table whose layout
marks this format; the executor reads the rows positionally, skipping the
comment lines and casting them to the declared types. It fails on any
mismatch between the bytes and the declaration; it never repairs, filters
or reshapes.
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
ALPHAMISSENSE_TSV_FORMAT = "alphamissense-tsv"

ALPHAMISSENSE_TSV_KIND = InstructionKind("alphamissense_tsv", "duckdb")

#: The pinned files' comment lines: three licence lines and the header.
COMMENT_LINES = 4


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the AlphaMissense TSV instruction field {key!r} must be a "
            "non-empty string"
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
            f"the AlphaMissense TSV decoder casts declared scalar columns "
            f"only; {column.get('name')!r} declares {document!r}"
        )
    return canonical_sql_type(logical.name)


class AlphaMissenseTsvPlanner:
    """Plan one no-input step per AlphaMissense member the graph reads."""

    component_id = "alphamissense_tsv"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != ALPHAMISSENSE_TSV_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the AlphaMissense asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the "
                    f"asset disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"alphamissense_tsv.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(ALPHAMISSENSE_TSV_KIND, {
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


class AlphaMissenseTsvExecutor:
    """Decode one member into the table its relation declares."""

    kinds = (ALPHAMISSENSE_TSV_KIND,)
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
                    "an AlphaMissense TSV instruction requires a non-empty "
                    "'columns' payload"
                )
            typed: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "an AlphaMissense TSV column declaration must be "
                        "an object"
                    )
                typed.append(
                    f"'{_text(column, 'name')}': '{_sql_type(column)}'"
                )
            sql = (
                "SELECT * FROM read_csv("
                f"'{location}', delim='\t', header=false, "
                f"skip={COMMENT_LINES}, nullstr='\\N', "
                f"columns={{{', '.join(typed)}}})"
            )
            view = service.relations.view(relation, sql)
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "ALPHAMISSENSE_TSV_FORMAT",
    "ALPHAMISSENSE_TSV_KIND",
    "AlphaMissenseTsvExecutor",
    "AlphaMissenseTsvPlanner",
    "COMMENT_LINES",
]
