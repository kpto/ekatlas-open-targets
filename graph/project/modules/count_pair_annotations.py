"""Count the annotation rows supporting each disease-phenotype pair.

The operation reads the resolved annotation rows — one row per annotation
the HPO annotation file states for a (disease, phenotype) pair, after the
pair's disease side has been resolved onto the disease namespace — and
states one row per distinct pair: the number of annotation rows the sources
support it with. The count is the row count, not a quality measure: it
counts statements, and a pair supported by one annotation and a pair
supported by a hundred are counted, not judged.

The operation states no grouping policy beyond the pair itself: which rows
reach it, and what an annotation row means, are declared elsewhere.
"""

from collections.abc import Sequence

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


class PairAnnotationCount(Shape):
    disease: Selection[str]
    phenotype: Selection[str]
    annotation_count: Selection[int]


COUNT_PAIR_ANNOTATIONS = RelationOperationSpec(
    name="count_pair_annotations",
    output=PairAnnotationCount,
    grain="one_per_group",
)

count_pair_annotations = RelationOperation(COUNT_PAIR_ANNOTATIONS)


class CountPairAnnotationsEmitter:
    """Emit the supporting annotation count per pair."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT disease, phenotype, count(*) AS annotation_count
FROM {relation}
GROUP BY disease, phenotype
"""


__all__ = [
    "COUNT_PAIR_ANNOTATIONS",
    "CountPairAnnotationsEmitter",
    "PairAnnotationCount",
    "count_pair_annotations",
]