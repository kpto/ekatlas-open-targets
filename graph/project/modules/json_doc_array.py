"""Decode a JSON document's declared array part into the table the graph
declares.

The document is one JSON object; the asset member names the array part after
``#`` as a dotted path (``hgnc_complete_set.json#response.docs``), the way the
OBO Graph decoder names its graph parts. The planner emits one no-input step
per asset table whose layout marks this format; the executor unnests the
declared array part and projects the declared columns. It decodes and
preserves: the array's members pass through as the engine reads them, the
declared types are the document's own, and it fails on any mismatch between
the document and the declaration. It never filters, joins, flattens or
reshapes.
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
JSON_DOC_ARRAY_FORMAT = "json-doc-array"

JSON_DOC_ARRAY_KIND = InstructionKind("json_doc_array", "duckdb")

_MINIMUM_OBJECT_SIZE = 64 * 1024 * 1024


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the JSON document array instruction field {key!r} must be a "
            "non-empty string"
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
        raise ValueError("a JSON document member must name a document part")
    return sql


class JsonDocArrayPlanner:
    """Plan one no-input step per JSON document array the graph reads."""

    component_id = "json_doc_array"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != JSON_DOC_ARRAY_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the JSON document array asset names no member for "
                    f"relation {table.relation_name!r}; the declaration and "
                    f"the asset disagree"
                )
            file_name, separator, part = member.partition("#")
            if not separator or not part or not file_name:
                raise ValueError(
                    f"the JSON document array member {member!r} for relation "
                    f"{table.relation_name!r} must be 'file.json#dotted.path'"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"json_doc_array.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(JSON_DOC_ARRAY_KIND, {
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


class JsonDocArrayExecutor:
    """Decode one JSON document array part into the table its relation declares."""

    kinds = (JSON_DOC_ARRAY_KIND,)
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
                    "a JSON document array instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "a JSON document array column declaration must be an object"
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
                    f"are absent from the JSON document part '{part}' at "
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
    "JSON_DOC_ARRAY_FORMAT",
    "JSON_DOC_ARRAY_KIND",
    "JsonDocArrayExecutor",
    "JsonDocArrayPlanner",
]
