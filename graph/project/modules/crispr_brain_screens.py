"""Decode the pinned CRISPRbrain screen metadata document.

The document is one JSON object keyed by screen name: 54 screen entries,
each stating a download URL, a hash URL and a metadata object, plus one
'__version' integer key. The planner emits one no-input step per asset
table whose layout marks this format; the executor reads the document,
checks every entry against the shape the relation declares and unnests one
row per screen entry, stating the document's own key as the row's screen
name. It decodes and preserves: the entry's own metadata keys and their
stated text, the version marker it checks but does not unnest, and the
document's entry order. It fails when the document or an entry does not
match the declaration; it never filters, joins or reshapes.
"""

import gzip
import json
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
SCREENS_FORMAT = "crispr-brain-screens-json"

SCREENS_KIND = InstructionKind("crispr_brain_screens", "duckdb")

#: The per-row column the decoder states besides the entry's own keys: the
#: document's own key, which names the screen.
SCREEN_NAME_COLUMN = "screen_name"

#: The entry-level keys every screen entry states besides its metadata.
ENTRY_COLUMNS = ("download_url", "hash_download_url")

#: The document's own version marker key, which is not a screen entry.
VERSION_KEY = "__version"


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the CRISPRbrain screens instruction field {key!r} must be a "
            "non-empty string"
        )
    return value


def _stated_text(value: Any, where: str) -> str:
    if not isinstance(value, str):
        raise ValueError(
            f"{where} states a non-string value of type {type(value).__name__!r}"
        )
    return value


def _decode_screens(location: str) -> dict[str, dict[str, Any]]:
    """Decode the document into one entry per screen, in the document's order."""
    with gzip.open(location, "rt", encoding="utf-8") as handle:
        document = json.load(handle)
    if not isinstance(document, dict):
        raise ValueError(
            f"the CRISPRbrain screens document at '{location}' is not a JSON "
            "object keyed by screen name"
        )
    version = document.get(VERSION_KEY)
    if not isinstance(version, int) or isinstance(version, bool):
        raise ValueError(
            f"the CRISPRbrain screens document at '{location}' states no "
            f"integer '{VERSION_KEY}' key; the document does not match the "
            "shape this decoder names"
        )
    entries: dict[str, dict[str, Any]] = {}
    for key, value in document.items():
        if key == VERSION_KEY:
            continue
        if not isinstance(value, dict):
            raise ValueError(
                f"the document key {key!r} does not map to a screen entry "
                "object; the document does not match the shape this decoder "
                "names"
            )
        if set(value) != {*ENTRY_COLUMNS, "metadata"}:
            raise ValueError(
                f"the screen entry {key!r} states the keys {sorted(value)}, "
                "not download_url, hash_download_url and metadata"
            )
        metadata = value["metadata"]
        if not isinstance(metadata, dict):
            raise ValueError(
                f"the screen entry {key!r} states no metadata object"
            )
        entries[key] = {
            "download_url": _stated_text(
                value["download_url"], f"the screen entry {key!r}",
            ),
            "hash_download_url": _stated_text(
                value["hash_download_url"], f"the screen entry {key!r}",
            ),
            "metadata": metadata,
        }
    if not entries:
        raise ValueError(
            f"the CRISPRbrain screens document at '{location}' states no "
            "screen entries"
        )
    return entries


def _render(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


class CrisprBrainScreensPlanner:
    """Plan one no-input step per screen-metadata member the graph reads."""

    component_id = "crispr_brain_screens"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != SCREENS_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the CRISPRbrain screens asset names no member for "
                    f"relation {table.relation_name!r}; the declaration and "
                    f"the asset disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"crispr_brain_screens.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(SCREENS_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{member.lstrip('/')}",
                    "columns": [column.name for column in table.columns],
                }),
            ))
        return tuple(steps)


class CrisprBrainScreensExecutor:
    """Decode one screen-metadata document into the table its relation declares."""

    kinds = (SCREENS_KIND,)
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
                    "a CRISPRbrain screens instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            for column in columns:
                if isinstance(column, str):
                    names.append(column)
                elif isinstance(column, Mapping):
                    names.append(_text(column, "name"))
                else:
                    raise ValueError(
                        "a CRISPRbrain screens column declaration must be a "
                        "name or an object"
                    )
            entries = _decode_screens(location)
            # The screen name is the decoder's own: the document states it as
            # the entry's key, not as a column inside the entry. The entry's
            # own keys are decoded by name; every other declared column is a
            # metadata key the entries must state.
            metadata_columns = [
                name for name in names
                if name != SCREEN_NAME_COLUMN and name not in ENTRY_COLUMNS
            ]
            for name in names:
                if name == SCREEN_NAME_COLUMN or name in ENTRY_COLUMNS:
                    continue
                for screen, entry in entries.items():
                    if name not in entry["metadata"]:
                        raise ValueError(
                            f"the screen entry {screen!r} states no metadata "
                            f"key {name!r}; the declaration and the document "
                            "disagree"
                        )
            for screen, entry in entries.items():
                stated = set(entry["metadata"])
                declared = set(metadata_columns)
                if stated != declared:
                    raise ValueError(
                        f"the screen entry {screen!r} states metadata keys "
                        f"{sorted(stated ^ declared)} that the declaration "
                        "does not cover; the document and the declaration "
                        "disagree"
                    )
            rows: list[dict[str, str]] = []
            for screen, entry in entries.items():
                row: dict[str, str] = {
                    SCREEN_NAME_COLUMN: screen,
                    "download_url": entry["download_url"],
                    "hash_download_url": entry["hash_download_url"],
                }
                for name in metadata_columns:
                    row[name] = _stated_text(
                        entry["metadata"][name],
                        f"the screen entry {screen!r} metadata key {name!r}",
                    )
                rows.append(row)
            value_rows = ",\n".join(
                "(" + ", ".join(_render(row[name]) for name in names) + ")"
                for row in rows
            )
            aliased = ", ".join(
                '"' + name.replace('"', '""') + '"' for name in names
            )
            sql = (
                f"SELECT * FROM (VALUES\n{value_rows}\n) AS t({aliased})"
            )
            reference = service.relations.materialize(relation, sql)
            return succeeded(context, reference)
        finally:
            service.engine.finish_step()


__all__ = [
    "ENTRY_COLUMNS",
    "SCREENS_FORMAT",
    "SCREENS_KIND",
    "SCREEN_NAME_COLUMN",
    "CrisprBrainScreensExecutor",
    "CrisprBrainScreensPlanner",
]