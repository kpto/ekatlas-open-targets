"""Collect the studies stated per drug-disease pair.

The operation reads pair-statement rows — one row per link a source states
between a drug identity, a disease identity and a study — and states one row
per (drug, disease) pair with at least one such link: the deduplicated list
of the studies whose links state the pair. A pair no row states is absent,
not empty; a study stated twice for one pair is stated once.

The operation carries no scope and no ordering policy: which links reach it
are declared in the row sources that feed it.
"""

from ekatlas import (
    Array,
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


class PairStudies(Shape):
    drug_id: Selection[str]
    disease_id: Selection[str]
    studies: Selection[Array[str]]


COLLECT_PAIR_STUDIES = RelationOperationSpec(
    name="collect_pair_studies",
    output=PairStudies,
    grain="one_per_group",
)

collect_pair_studies = RelationOperation(COLLECT_PAIR_STUDIES)


class CollectPairStudiesEmitter:
    """Emit the deduplicated study list per drug-disease pair."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT drug_id, disease_id, list(DISTINCT study_id) AS studies
FROM {relation}
GROUP BY drug_id, disease_id
"""


__all__ = [
    "COLLECT_PAIR_STUDIES",
    "CollectPairStudiesEmitter",
    "PairStudies",
    "collect_pair_studies",
]
