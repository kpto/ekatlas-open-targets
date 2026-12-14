"""Decode the pinned CRISPRbrain per-study hit tables into two tables.

The member is a glob of gzipped, comma-separated, headered files — the
release's per-study hit tables. The 54 pinned files state two header
shapes that differ semantically: 45 files state a 12-column hit-call table
with a Hit Class column, and 9 files state a different 7-column
perturbation-measurement table without one. Each source relation names one
shape. The planner emits one no-input step per asset table whose layout
marks this format; the executor sniffs every file's header, decodes the
files whose header states the relation's own declared columns, and states
each decoded row's study name as the file's own name stem — which the
metadata document's screen keys confirm. A file whose header matches no
declared shape of the asset fails the decode. It decodes and preserves: the
files' own column names, their values and their row order within each
file. It never filters for a domain reason, joins, renames columns or
reshapes.
"""

import glob as glob_module
import gzip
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
STUDIES_FORMAT = "crispr-brain-studies-csv"

STUDIES_KIND = InstructionKind("crispr_brain_studies", "duckdb")

#: The per-row column the decoder states besides the files' own columns: the
#: file's name stem, which the metadata document's keys confirm is the screen
#: name.
STUDY_COLUMN = "study"


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the CRISPRbrain studies instruction field {key!r} must be a "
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
            f"the CRISPRbrain studies decoder casts declared scalar columns "
            f"only; {column.get('name')!r} declares {document!r}"
        )
    return canonical_sql_type(logical.name)


def _study_expression(member: str) -> str:
    """The SQL that states one file's study name from its path.

    The study name is the file's own name stem: the directory prefix comes
    off and the member's literal suffix — the pattern's tail after the glob
    star — comes off the stem. The metadata document's screen keys confirm
    the stems are the screen names; a renamed file would move its rows'
    study name.
    """
    suffix = member.partition("*")[2]
    if not suffix:
        raise ValueError(
            f"the CRISPRbrain studies member {member!r} must name the files "
            f"by a glob whose suffix is the files' own extension"
        )
    escaped = suffix.replace(".", "[.]")
    return (
        "regexp_replace(regexp_replace(filename, '^.*/', ''), "
        f"'{escaped}$', '')"
    )


def _header(path: str) -> str:
    """The header line one file states, as its own first row."""
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        return handle.readline().rstrip("\r\n")


class CrisprBrainStudiesPlanner:
    """Plan one no-input step per hit-table relation the graph reads."""

    component_id = "crispr_brain_studies"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        # The file set's declared shapes come from every source relation the
        # asset backs — read or not — because the decoder routes each file by
        # the header it states, and a shape may be declared for routing while
        # no relation reads it.
        declared: dict[str, dict[str, Any]] = {}
        for relation in model.data.source_relations:
            if relation.asset is not None:
                declared.setdefault(
                    relation.asset.name, {},
                )[relation.name] = relation
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != STUDIES_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the CRISPRbrain studies asset names no member for "
                    f"relation {table.relation_name!r}; the declaration and "
                    f"the asset disagree"
                )
            # Every member relation of this asset names one header, and the
            # decoder routes each file to the relation whose declared columns
            # its header states.
            asset_relations = declared.get(table.asset.name, {})
            shapes = []
            for member_relation in layout.members:
                sibling = asset_relations.get(member_relation)
                if sibling is None:
                    raise ValueError(
                        f"the CRISPRbrain studies asset names member "
                        f"{member_relation!r} but no relation declares it; "
                        f"the declaration and the asset disagree"
                    )
                shapes.append({
                    "relation": member_relation,
                    "columns": [
                        column.name
                        for column in sibling.columns
                        if column.name != STUDY_COLUMN
                    ],
                })
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"crispr_brain_studies.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(STUDIES_KIND, {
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
                    "shapes": shapes,
                }),
            ))
        return tuple(steps)


class CrisprBrainStudiesExecutor:
    """Decode one hit-table shape into the table its relation declares."""

    kinds = (STUDIES_KIND,)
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
                    "a CRISPRbrain studies instruction requires a non-empty "
                    "'columns' payload"
                )
            typed: list[tuple[str, str]] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "a CRISPRbrain studies column declaration must be an "
                        "object"
                    )
                typed.append((_text(column, "name"), _sql_type(column)))
            shapes = payload.get("shapes")
            if not isinstance(shapes, list) or not shapes:
                raise ValueError(
                    "a CRISPRbrain studies instruction requires a non-empty "
                    "'shapes' payload"
                )
            declared_headers: set[str] = set()
            for shape in shapes:
                if not isinstance(shape, Mapping):
                    raise ValueError(
                        "a CRISPRbrain studies shape declaration must be an "
                        "object"
                    )
                shape_columns = shape.get("columns")
                if not isinstance(shape_columns, list) or not shape_columns:
                    raise ValueError(
                        "a CRISPRbrain studies shape declares no columns"
                    )
                declared_headers.add(
                    ",".join(str(name) for name in shape_columns)
                )
            # The scan declares the files' own columns only: the study name
            # is the decoder's own, stated from the file's name.
            file_columns = [
                (name, sql_type)
                for name, sql_type in typed
                if name != STUDY_COLUMN
            ]
            if not file_columns:
                raise ValueError(
                    "a CRISPRbrain studies relation declares no file column "
                    "to scan"
                )
            expected_header = ",".join(name for name, _ in file_columns)
            matched: list[str] = []
            for path in sorted(glob_module.glob(location)):
                header = _header(path)
                if header == expected_header:
                    matched.append(path)
                elif header not in declared_headers:
                    raise ValueError(
                        f"the file {path!r} states the header {header!r}, "
                        f"which no relation of this asset declares; the "
                        f"decoder fails rather than guess a shape"
                    )
            if not matched:
                raise ValueError(
                    f"no file under {location!r} states the header "
                    f"{expected_header!r}"
                )
            declared = ", ".join(
                "'" + name.replace("'", "''") + "': '" + sql_type + "'"
                for name, sql_type in file_columns
            )
            paths = ", ".join(
                "'" + path.replace("'", "''") + "'" for path in matched
            )
            scan = (
                f"read_csv([{paths}], delim=',', header=true, "
                f"filename=true, columns={{{declared}}})"
            )
            projection = ", ".join(
                f'CAST("{name}" AS {sql_type}) AS "{name}"'
                for name, sql_type in file_columns
            )
            study = _study_expression(member)
            sql = (
                f"SELECT {projection}, {study} AS "
                f'"{STUDY_COLUMN}" FROM {scan}'
            )
            view = service.relations.view(relation, sql)
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "STUDIES_FORMAT",
    "STUDIES_KIND",
    "STUDY_COLUMN",
    "CrisprBrainStudiesExecutor",
    "CrisprBrainStudiesPlanner",
]