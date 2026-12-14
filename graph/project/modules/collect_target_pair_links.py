"""Collect the diseases and studies stated per drug-target pair.

The operation reads joined pair-link rows — one row per link a mechanism
candidate states between a drug accession and a target gene, per clinical-
report mapping link stating that drug — and states one row per (drug,
target) pair with at least one such link: the deduplicated list of the
diseases and the studies whose links state the pair. A pair no row states is
absent, not empty; a disease or study stated twice for one pair is stated
once.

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


class TargetPairLinks(Shape):
    drug_id: Selection[str]
    target_id: Selection[str]
    diseases: Selection[Array[str]]
    studies: Selection[Array[str]]


COLLECT_TARGET_PAIR_LINKS = RelationOperationSpec(
    name="collect_target_pair_links",
    output=TargetPairLinks,
    grain="one_per_group",
)

collect_target_pair_links = RelationOperation(COLLECT_TARGET_PAIR_LINKS)


class CollectTargetPairLinksEmitter:
    """Emit the deduplicated disease and study lists per drug-target pair."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT "left".chembl_ids AS drug_id, "left".targets AS target_id,
       list(DISTINCT "right".diseaseId) AS diseases,
       list(DISTINCT "right".studyId) AS studies
FROM {relation}
GROUP BY "left".chembl_ids, "left".targets
"""


__all__ = [
    "COLLECT_TARGET_PAIR_LINKS",
    "CollectTargetPairLinksEmitter",
    "TargetPairLinks",
    "collect_target_pair_links",
]
