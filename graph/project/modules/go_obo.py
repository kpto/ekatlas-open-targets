"""Decode the pinned Gene Ontology OBO text file into the stanza table.

The file is the classic OBO text format: header lines, then stanzas opened
by a ``[Term]`` or ``[Typedef]`` line and closed by a blank line, each line
one ``tag: value``. The planner emits one no-input step per asset table
whose layout marks this format; the executor walks the file and decodes
every stanza it states — terms and property definitions alike — keeping each
stanza's own type tag: the identity and label tags, the obsolescence flag,
the alternative-identifier list and every remaining tag line as one
relationship, its tag, its value as stated and the display comment after
``!`` kept separate. It decodes and preserves: every stanza, every
relationship line and the absence of an optional tag stay as the file states
them; it fails on a stanza of an unknown type, a stanza without an
identifier or a line that is not a tag line. It never filters, joins,
translates identifiers or reshapes.
"""

import json
import os
import tempfile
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
GO_OBO_FORMAT = "go-obo-text"

GO_OBO_KIND = InstructionKind("go_obo", "duckdb")

#: The file's scalar metadata tags: they state the stanza's own identity,
#: label, scope, obsolescence, alternative identifiers, definition, synonyms,
#: free text, subsets, cross-references or provenance — never a relationship
#: to another object. Every other tag line states a relationship.
_SCALAR_TAGS = frozenset({
    "id",
    "name",
    "namespace",
    "is_obsolete",
    "alt_id",
    "def",
    "synonym",
    "comment",
    "subset",
    "xref",
    "creation_date",
    "created_by",
    "property_value",
})

_KNOWN_STANZA_TYPES = frozenset({"Term", "Typedef"})


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the OBO text instruction field {key!r} must be a non-empty string"
        )
    return value


def _split_tag(line: str, where: str) -> tuple[str, str]:
    tag, separator, rest = line.partition(":")
    if not separator:
        raise ValueError(
            f"{where} states a line outside any tag form: {line!r}"
        )
    return tag, rest[1:] if rest.startswith(" ") else rest


def _relationship(
    value: str,
) -> tuple[str, str | None]:
    """The object value and the display comment one relationship line states."""
    object_part, separator, comment = value.partition(" ! ")
    if not separator:
        return value, None
    return object_part, comment


def _decode_stanzas(location: str) -> list[dict[str, Any]]:
    """Decode every stanza the pinned OBO text file states."""
    rows: list[dict[str, Any]] = []
    kind: str | None = None
    tags: list[tuple[str, str]] = []
    where = "the file header"

    def close_stanza() -> None:
        nonlocal kind, tags
        if kind is None:
            return
        if kind not in _KNOWN_STANZA_TYPES:
            raise ValueError(
                f"the OBO text at '{location}' states a stanza of unknown "
                f"type [{kind}] at {where}"
            )
        stated: dict[str, str] = {}
        for tag, value in tags:
            stated.setdefault(tag, value)
        identifier = stated.get("id")
        if identifier is None:
            raise ValueError(
                f"the OBO text at '{location}' states a [{kind}] stanza at "
                f"{where} without an identifier"
            )
        obsolete_raw = stated.get("is_obsolete")
        obsolete: bool | None
        if obsolete_raw is None:
            obsolete = None
        elif obsolete_raw == "true":
            obsolete = True
        elif obsolete_raw == "false":
            obsolete = False
        else:
            raise ValueError(
                f"the [{kind}] stanza {identifier} at {where} states an "
                f"is_obsolete value the decoder cannot read: "
                f"{obsolete_raw!r}"
            )
        rows.append({
            "id": identifier,
            "name": stated.get("name"),
            "namespace": stated.get("namespace"),
            "kind": kind,
            "is_obsolete": obsolete,
            "alt_id": [value for tag, value in tags if tag == "alt_id"],
            "relationships": [
                {
                    "tag": tag,
                    "value": object_part,
                    "comment": comment,
                }
                for tag, value in tags
                if tag not in _SCALAR_TAGS
                for object_part, comment in [_relationship(value)]
            ],
        })
        kind, tags = None, []

    with open(location, encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            line = line.rstrip("\n")
            if not line.strip():
                close_stanza()
                continue
            if line.startswith("["):
                close_stanza()
                if not line.endswith("]"):
                    raise ValueError(
                        f"the OBO text at '{location}' states a malformed "
                        f"stanza opener at line {number}: {line!r}"
                    )
                kind = line[1:-1]
                where = f"line {number}"
                continue
            if kind is None:
                # Before the first stanza opener the file states its header
                # metadata; the header is not a stanza and backs no field.
                continue
            tags.append(_split_tag(line, f"line {number}"))
        close_stanza()
    if not rows:
        raise ValueError(
            f"the OBO text at '{location}' states no stanza"
        )
    return rows


class GoOboPlanner:
    """Plan one no-input step per OBO text member the graph reads."""

    component_id = "go_obo"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != GO_OBO_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the OBO text asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    f"disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"go_obo.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(GO_OBO_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{member.lstrip('/')}",
                    "columns": [column.name for column in table.columns],
                }),
            ))
        return tuple(steps)


class GoOboExecutor:
    """Decode one OBO text member into the table its relation declares."""

    kinds = (GO_OBO_KIND,)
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
                    "an OBO text instruction requires a non-empty 'columns' "
                    "payload"
                )
            names: list[str] = []
            for column in columns:
                if isinstance(column, str):
                    names.append(column)
                elif isinstance(column, Mapping):
                    names.append(_text(column, "name"))
                else:
                    raise ValueError(
                        "an OBO text column declaration must be a name or "
                        "an object"
                    )
            rows = _decode_stanzas(location)
            decoded = rows[0]
            for name in names:
                if name not in decoded:
                    raise ValueError(
                        f"the OBO decoder states no field {name!r}; the "
                        f"declaration and the document disagree"
                    )
            handle, temporary = tempfile.mkstemp(suffix=".jsonl")
            try:
                with os.fdopen(handle, "w", encoding="utf-8") as stream:
                    for row in rows:
                        stream.write(
                            json.dumps({name: row[name] for name in names})
                            + "\n",
                        )
                reference = service.relations.materialize(
                    relation,
                    f"SELECT * FROM read_json_auto('{temporary}')",
                )
            finally:
                os.unlink(temporary)
            return succeeded(context, reference)
        finally:
            service.engine.finish_step()


__all__ = [
    "GO_OBO_FORMAT",
    "GO_OBO_KIND",
    "GoOboExecutor",
    "GoOboPlanner",
]