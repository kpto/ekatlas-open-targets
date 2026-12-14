"""Decode the pinned ENCODE rE2G candidate-link file set into one table.

The member is a glob of gzipped, tab-separated, headered files — the rE2G
release's element-gene link files, whose ``.bed.gz`` extension hides the
headered TSV format. Every pinned file states the same header. The planner
emits one no-input step per asset table whose layout marks this format; the
executor scans the glob with the engine's CSV reader at the declared column
types, keeps every row of every file, and states each row's source file
accession: the file's own name stem, which the release's download manifest
confirms is the ENCODE file accession. It decodes and preserves: the file's
own column names, its nulls and its row order within each file. It fails when
the files' headers do not match the declaration. It never filters, joins,
renames columns or reshapes.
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
ENCODE_RE2G_FORMAT = "encode-re2g-tsv"

ENCODE_RE2G_KIND = InstructionKind("encode_re2g", "duckdb")

#: The per-row column the decoder states besides the file's own columns.
ACCESSION_COLUMN = "file_accession"


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the rE2G instruction field {key!r} must be a non-empty string"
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
            f"the rE2G decoder casts declared scalar columns only; "
            f"{column.get('name')!r} declares {document!r}"
        )
    return canonical_sql_type(logical.name)


def _accession_expression(member: str) -> str:
    """The SQL that states one file's accession from its path.

    The accession is the file's own name stem: the directory prefix comes
    off and the member's literal suffix — the pattern's tail after the
    glob star — comes off the stem.
    """
    suffix = member.partition("*")[2]
    if not suffix:
        raise ValueError(
            f"the rE2G member {member!r} must name the files by a glob "
            f"whose suffix is the files' own extension"
        )
    escaped = suffix.replace(".", "[.]")
    return (
        "regexp_replace(regexp_replace(filename, '^.*/', ''), "
        f"'{escaped}$', '')"
    )


class EncodeRe2gPlanner:
    """Plan one no-input step per rE2G file-set member the graph reads."""

    component_id = "encode_re2g"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != ENCODE_RE2G_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the rE2G asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    f"disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"encode_re2g.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(ENCODE_RE2G_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{member.lstrip('/')}",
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


class EncodeRe2gExecutor:
    """Decode one rE2G file set into the table its relation declares."""

    kinds = (ENCODE_RE2G_KIND,)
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
                    "an rE2G instruction requires a non-empty 'columns' "
                    "payload"
                )
            typed: list[tuple[str, str]] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "an rE2G column declaration must be an object"
                    )
                typed.append((_text(column, "name"), _sql_type(column)))
            # The accession column is the decoder's own: the files state it
            # as their name, not as a column, so the scan declares the
            # files' own columns only.
            file_columns = [
                (name, sql_type)
                for name, sql_type in typed
                if name != ACCESSION_COLUMN
            ]
            if not file_columns:
                raise ValueError(
                    "an rE2G relation declares no file column to scan"
                )
            declared = ", ".join(
                "'" + name.replace("'", "''") + "': '" + sql_type + "'"
                for name, sql_type in file_columns
            )
            scan = (
                f"read_csv('{location}', delim='\t', header=true, "
                f"filename=true, columns={{{declared}}})"
            )
            projection = ", ".join(
                f'CAST("{name}" AS {sql_type}) AS "{name}"'
                for name, sql_type in file_columns
            )
            accession = _accession_expression(member)
            sql = (
                f"SELECT {projection}, {accession} AS "
                f'"{ACCESSION_COLUMN}" FROM {scan}'
            )
            view = service.relations.view(relation, sql)
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "ACCESSION_COLUMN",
    "ENCODE_RE2G_FORMAT",
    "ENCODE_RE2G_KIND",
    "EncodeRe2gExecutor",
    "EncodeRe2gPlanner",
]