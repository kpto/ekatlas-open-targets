"""Summarise the DepMap effect-matrix cells into one row per gene label.

The operation reads the decoded matrix cells — one row per model-gene pair,
the effect value or null — and states, for every gene label the matrix
carries: the number of models the file states a non-empty effect for, and
the most negative effect the file states for it. An empty cell is not a
reading and never counts; a gene label whose cells are all empty would
state no effect and carry a null most-negative effect. No label is dropped
and no threshold is applied.
"""

from ekatlas import (
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class GeneEffectSummary(Shape):
    gene_label: Selection[str]
    models_stated: Selection[int]
    most_negative_effect: Selection[float]


DEPMAP_GENE_EFFECT_SUMMARY = RelationOperationSpec(
    name="depmap_gene_effect_summary",
    output=GeneEffectSummary,
    grain="one_per_group",
)

depmap_gene_effect_summary = RelationOperation(DEPMAP_GENE_EFFECT_SUMMARY)


class DepMapGeneEffectSummaryEmitter:
    """Emit the per-gene-label effect summary over matrix cells."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT gene_label AS gene_label,
       count(gene_effect) AS models_stated,
       min(gene_effect) AS most_negative_effect
FROM {relation}
GROUP BY gene_label
"""


__all__ = [
    "DEPMAP_GENE_EFFECT_SUMMARY",
    "DepMapGeneEffectSummaryEmitter",
    "GeneEffectSummary",
    "depmap_gene_effect_summary",
]
