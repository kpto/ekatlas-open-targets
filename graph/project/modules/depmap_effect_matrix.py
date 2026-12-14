"""Decode the pinned DepMap wide CRISPR effect matrix into its cells.

The matrix is one wide CSV: a model-identifier column, then one column per
gene labelled in the file's 'SYMBOL (entrez)' form, every cell an effect
value or empty. The engine's CSV reader takes about eighty seconds per scan
of the file's 18,435 columns; this adapter streams the file with the
standard CSV reader instead and writes the cells it reads to a
tab-separated file beneath the execution's temporary storage, then
registers that file as the relation the source relation names.

The adapter decodes and preserves: every model-gene cell passes through —
an empty cell becomes a null effect, never a zero — and it fails on any
mismatch between the bytes and the declared cell table. It never filters,
joins, resolves, deduplicates or aggregates.
"""

import csv
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from ekatlas.distribution.interpreter.model.public import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    TemporaryStorage,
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
DEPMAP_EFFECT_MATRIX_FORMAT = "depmap-effect-matrix"

DEPMAP_EFFECT_MATRIX_KIND = InstructionKind("depmap_effect_matrix", "duckdb")


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the DepMap effect-matrix instruction field {key!r} must be a "
            f"non-empty string"
        )
    return value


def _decode(location: str, cells: Path) -> None:
    """Stream the wide matrix into the melted cell file, preserving cells."""
    with open(location, newline="", encoding="utf-8") as source, open(
        cells, "w", newline="", encoding="utf-8",
    ) as target:
        reader = csv.reader(source)
        try:
            header = next(reader)
        except StopIteration as error:
            raise ValueError(
                f"the effect matrix at {location!r} states no header row"
            ) from error
        labels = header[1:]
        if not labels:
            raise ValueError(
                f"the effect matrix at {location!r} states no gene column"
            )
        for position, label in enumerate(labels, start=2):
            if not label.strip():
                raise ValueError(
                    f"the effect matrix header states an empty gene label at "
                    f"column {position}"
                )
            if "\t" in label:
                raise ValueError(
                    f"the effect matrix gene label {label!r} carries a tab; "
                    f"the cell file cannot carry it"
                )
        if len(set(labels)) != len(labels):
            raise ValueError(
                "the effect matrix header states duplicate gene labels; the "
                "cell table names one label per column"
            )
        width = len(header)
        target.write("model_id\tgene_label\tgene_effect\n")
        for number, row in enumerate(reader, start=2):
            if len(row) != width:
                raise ValueError(
                    f"the effect matrix row {number} carries {len(row)} "
                    f"cells; the header states {width}"
                )
            model_id = row[0]
            if not model_id:
                raise ValueError(
                    f"the effect matrix row {number} states no model "
                    f"identifier"
                )
            values: list[str] = []
            for label, value in zip(labels, row[1:]):
                if "\t" in value:
                    raise ValueError(
                        f"the effect matrix cell for model {model_id} and "
                        f"gene {label} carries a tab; the cell file cannot "
                        f"carry it"
                    )
                values.append(f"{model_id}\t{label}\t{value}")
            target.write("\n".join(values))
            target.write("\n")


class DepMapEffectMatrixPlanner:
    """Plan one no-input step per DepMap effect-matrix member."""

    component_id = "depmap_effect_matrix"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != DEPMAP_EFFECT_MATRIX_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the DepMap effect-matrix asset names no member for "
                    f"relation {table.relation_name!r}; the declaration and "
                    f"the asset disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"depmap_effect_matrix.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(DEPMAP_EFFECT_MATRIX_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{member.lstrip('/')}",
                }),
            ))
        return tuple(steps)


class DepMapEffectMatrixExecutor:
    """Decode one effect-matrix member into its declared cell table."""

    kinds = (DEPMAP_EFFECT_MATRIX_KIND,)
    resources = (DuckDbService, TemporaryStorage)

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
            storage = context.resources.get(TemporaryStorage)
            cells = Path(storage.root) / f"{relation}.tsv"
            _decode(location, cells)
            path = str(cells).replace("'", "''")
            sql = (
                f"SELECT * FROM read_csv('{path}', delim='\t', header=true, "
                f"columns={{'model_id': 'VARCHAR', 'gene_label': 'VARCHAR', "
                f"'gene_effect': 'DOUBLE'}})"
            )
            view = service.relations.view(relation, sql)
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "DEPMAP_EFFECT_MATRIX_FORMAT",
    "DEPMAP_EFFECT_MATRIX_KIND",
    "DepMapEffectMatrixExecutor",
    "DepMapEffectMatrixPlanner",
]
