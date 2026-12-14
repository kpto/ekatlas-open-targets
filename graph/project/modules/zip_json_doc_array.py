"""Decode a zip-compressed JSON document's declared array part into the table
the graph declares.

The archive holds one JSON document; the asset member names the archive's
member and the document's array part after ``#`` as a dotted path
(``drug-drugsfda-0001-of-0001.json#results``). The planner emits one no-input
step per asset table whose layout marks this format; the executor extracts
the member to a temporary file — a format decode, not a transformation —
unnests the declared array part, projects exactly the declared columns, and
checks the unnested row count against the total the document's own meta block
states, failing on any mismatch. The extracted file is removed once the
table is materialized. It decodes and preserves: the array's members pass
through as the engine reads them, the declared types are the document's own,
and it fails on any column the document does not expose. It never filters,
joins, flattens or reshapes.
"""

import shutil
import tempfile
import zipfile
from collections.abc import Mapping, Sequence
from pathlib import Path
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
ZIP_JSON_DOC_ARRAY_FORMAT = "zip-json-doc-array"

ZIP_JSON_DOC_ARRAY_KIND = InstructionKind("zip_json_doc_array", "duckdb")

_MINIMUM_OBJECT_SIZE = 64 * 1024 * 1024


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the zip JSON document array instruction field {key!r} must be "
            "a non-empty string"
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


def _extract_member(archive: str, member: str, target_dir: str) -> str:
    """Decode one archive member to a temporary file, as it is compressed."""
    destination = Path(target_dir) / Path(member).name
    with zipfile.ZipFile(archive) as handle:
        with handle.open(member) as source, destination.open("wb") as target:
            shutil.copyfileobj(source, target)
    return str(destination)


class ZipJsonDocArrayPlanner:
    """Plan one no-input step per zip JSON document the graph reads."""

    component_id = "zip_json_doc_array"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != ZIP_JSON_DOC_ARRAY_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the zip JSON document array asset names no member for "
                    f"relation {table.relation_name!r}; the declaration and "
                    f"the asset disagree"
                )
            file_name, separator, part = member.partition("#")
            if not separator or not part or not file_name:
                raise ValueError(
                    f"the zip JSON document array member {member!r} for "
                    f"relation {table.relation_name!r} must be "
                    f"'file.json#dotted.path'"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"zip_json_doc_array.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(ZIP_JSON_DOC_ARRAY_KIND, {
                    "relation": table.relation,
                    "location": locator,
                    "member": member,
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


class ZipJsonDocArrayExecutor:
    """Decode one zip JSON document part into its declared table."""

    kinds = (ZIP_JSON_DOC_ARRAY_KIND,)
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
            member = _text(payload, "member")
            columns = payload.get("columns")
            if not isinstance(columns, list) or not columns:
                raise ValueError(
                    "a zip JSON document array instruction requires a "
                    "non-empty 'columns' payload"
                )
            names: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "a zip JSON document array column declaration must "
                        "be an object"
                    )
                names.append(_text(column, "name"))
            file_name, separator, part = member.partition("#")
            if not separator or not part or not file_name:
                raise ValueError(
                    f"the zip JSON document array member {member!r} must be "
                    f"'file.json#dotted.path'"
                )
            temporary = tempfile.mkdtemp(prefix="zip_json_doc_array_")
            try:
                document = _extract_member(location, file_name, temporary)
                size = Path(document).stat().st_size
                inner = (
                    f"SELECT unnest({_scan_path(part)}) AS item "
                    f"FROM read_json_auto('{document}', "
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
                        f"are absent from the JSON document part '{part}' in "
                        f"'{location}'; the document exposes "
                        f"{', '.join(sorted(described)) or 'no columns'}"
                    )
                stated = service.relations.query(
                    f"SELECT \"meta\".results.total "
                    f"FROM read_json_auto('{document}', "
                    f"maximum_object_size={max(size * 2, _MINIMUM_OBJECT_SIZE)})",
                ).fetchall()
                stated_total = stated[0][0] if stated else None
                if stated_total is None:
                    raise RuntimeError(
                        f"the JSON document at '{location}' states no "
                        f"meta.results.total; the decoder checks its "
                        f"unnested row count against that stated total"
                    )
                counted = service.relations.query(
                    f"SELECT count(*) FROM ({inner})",
                ).fetchall()[0][0]
                if counted != stated_total:
                    raise RuntimeError(
                        f"the JSON document at '{location}' states "
                        f"{stated_total} result(s) in its meta block but "
                        f"its '{part}' part unnests to {counted}; the "
                        f"document and the decoder disagree"
                    )
                projection = ", ".join(
                    f'item."{name}" AS "{name}"' for name in names
                )
                reference = service.relations.materialize(
                    relation,
                    f"SELECT {projection} FROM ({inner})",
                )
            finally:
                shutil.rmtree(temporary, ignore_errors=True)
            return succeeded(context, reference)
        finally:
            service.engine.finish_step()


__all__ = [
    "ZIP_JSON_DOC_ARRAY_FORMAT",
    "ZIP_JSON_DOC_ARRAY_KIND",
    "ZipJsonDocArrayExecutor",
    "ZipJsonDocArrayPlanner",
]
