"""Decode OBO Graph JSON documents into the tables the graph declares.

An OBO Graph JSON document carries one or more graphs; each graph states
``nodes`` and ``edges`` arrays. The planner emits one no-input step per asset
table whose layout marks this format; the executor unnests the declared array
part of the document and projects the declared columns. It decodes and
preserves: the nested node/edge structures pass through as the engine reads
them, the declared types are the source's own (string, boolean, list, struct),
and it fails on any mismatch between the document and the declaration. It
never filters, joins, flattens or reshapes.

A member names the document part after ``#`` as a dotted path
(``efo_otar_slim.json#graphs.0.nodes``); numeric segments index arrays, and
the decoder reads the document's graphs as the engine states them, one-based.
The single JSON object in these documents exceeds the engine's default object
cap, so the decoder raises the cap to twice the pinned file's size.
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
OBO_GRAPH_JSON_FORMAT = "obo-graph-json"

OBO_GRAPH_KIND = InstructionKind("obo_graph", "duckdb")

_MINIMUM_OBJECT_SIZE = 64 * 1024 * 1024


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the OBO Graph instruction field {key!r} must be a non-empty string"
        )
    return value


def _scan_path(part: str) -> str:
    """Render a dotted member path as the engine's unnest argument."""
    sql = ""
    for segment in part.split("."):
        if segment.isdigit():
            sql += f"[{int(segment) + 1}]"
        elif sql.endswith("]"):
            sql += f".{segment}"
        else:
            sql += f"{'' if not sql else '.'}{segment}"
    if not sql:
        raise ValueError("an OBO Graph member must name a document part")
    return sql


class OboGraphPlanner:
    """Plan one no-input step per OBO Graph part the graph reads."""

    component_id = "obo_graph"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != OBO_GRAPH_JSON_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the OBO Graph asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    f"disagree"
                )
            file_name, separator, part = member.partition("#")
            if not separator or not part or not file_name:
                raise ValueError(
                    f"the OBO Graph member {member!r} for relation "
                    f"{table.relation_name!r} must be 'file.json#dotted.path'"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"obo_graph.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(OBO_GRAPH_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{file_name.lstrip('/')}",
                    "part": part,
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


class OboGraphExecutor:
    """Decode one OBO Graph part into the table its relation declares."""

    kinds = (OBO_GRAPH_KIND,)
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
            part = _text(payload, "part")
            columns = payload.get("columns")
            if not isinstance(columns, list) or not columns:
                raise ValueError(
                    "an OBO Graph instruction requires a non-empty 'columns' "
                    "payload"
                )
            names: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "an OBO Graph column declaration must be an object"
                    )
                names.append(_text(column, "name"))
            size = os.path.getsize(location)
            inner = (
                f"SELECT unnest({_scan_path(part)}) AS item "
                f"FROM read_json_auto('{location}', "
                f"maximum_object_size={max(size * 2, _MINIMUM_OBJECT_SIZE)})"
            )
            described = {
                str(row[0])
                for row in service.relations.query(
                    f"DESCRIBE SELECT item.* FROM ({inner})",
                ).fetchall()
            }
            missing = [name for name in names if name not in described]
            if missing:
                raise RuntimeError(
                    f"declared field(s) {', '.join(repr(name) for name in missing)} "
                    f"are absent from the OBO Graph part '{part}' at "
                    f"'{location}'; the document exposes "
                    f"{', '.join(sorted(described)) or 'no columns'}"
                )
            projection = ", ".join(
                f'item."{name}" AS "{name}"' for name in names
            )
            view = service.relations.view(
                relation,
                f"SELECT {projection} FROM ({inner})",
            )
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "OBO_GRAPH_JSON_FORMAT",
    "OBO_GRAPH_KIND",
    "OboGraphExecutor",
    "OboGraphPlanner",
]