"""Decode a JSON Lines file into the table the graph declares.

The file is one JSON object per line; the shipped readers' JSON scan infers
one schema from a sample of the document, which fails when a line carries a
key no sampled line states. This adapter reads the file with the engine's
name-unioning JSON scan over the whole file, so a line may state keys no
earlier line states and the keys a line omits stay null; it projects exactly
the declared columns and fails on any column the document does not expose.
It never filters, joins, flattens or reshapes.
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
JSONL_FORMAT = "jsonl"

JSONL_KIND = InstructionKind("jsonl_records", "duckdb")

_MINIMUM_OBJECT_SIZE = 64 * 1024 * 1024


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the JSON Lines instruction field {key!r} must be a "
            "non-empty string"
        )
    return value


class JsonlRecordsPlanner:
    """Plan one no-input step per JSON Lines file the graph reads."""

    component_id = "jsonl_records"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != JSONL_FORMAT:
                continue
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"jsonl_records.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(JSONL_KIND, {
                    "relation": table.relation,
                    "location": locator,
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


class JsonlRecordsExecutor:
    """Decode one JSON Lines file into the table its relation declares."""

    kinds = (JSONL_KIND,)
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
                raise RuntimeError(
                    "a JSON Lines instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise RuntimeError(
                        "a JSON Lines instruction column declaration must "
                        "be an object"
                    )
                names.append(_text(column, "name"))
            size = os.path.getsize(location)
            scan = (
                f"read_json_auto('{location}', union_by_name=true, "
                f"sample_size=-1, maximum_object_size="
                f"{max(size * 2, _MINIMUM_OBJECT_SIZE)})"
            )
            described = {
                str(row[0])
                for row in service.relations.query(
                    f"DESCRIBE SELECT * FROM {scan}",
                ).fetchall()
            }
            missing = [name for name in names if name not in described]
            if missing:
                raise RuntimeError(
                    f"declared field(s) {', '.join(repr(name) for name in missing)} "
                    f"are absent from the JSON Lines file '{location}'; the "
                    f"file exposes "
                    f"{', '.join(sorted(described)) or 'no columns'}"
                )
            projection = ", ".join(f'"{name}"' for name in names)
            view = service.relations.view(
                relation,
                f"SELECT {projection} FROM {scan}",
            )
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "JSONL_FORMAT",
    "JSONL_KIND",
    "JsonlRecordsExecutor",
    "JsonlRecordsPlanner",
]
