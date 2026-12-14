"""The propagation mechanics: each scored evidence row at every lineage
disease of the disease the row states, flat under one meaning."""

from typing import cast

from ekatlas import (
    Definition,
    Omitted,
    RowSource,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.derived.disease_ancestor_closure.relation import (
    DiseaseAncestorClosure,
)
from project.relation.derived.gene2phenotype_scored_evidence.relation import (
    Gene2PhenotypeScoredEvidence,
)
from project.relation.derived.intogen_scored_evidence.relation import (
    IntogenScoredEvidence,
)

scored_rows = IntogenScoredEvidence.row_source().union(
    cast(
        RowSource[IntogenScoredEvidence],
        Gene2PhenotypeScoredEvidence.row_source(),
    ),
)

propagated_rows = scored_rows.join(
    DiseaseAncestorClosure.row_source(),
    on=lambda scored, lineage: (scored.disease_id, lineage.term),
    how="inner",
)


class PropagatedScoredEvidence(Stage(propagated_rows)):
    options = StageOptions(
        name="propagated_scored_evidence",
        definition=Definition(
            grain=(
                "one row per scored evidence row and each lineage disease "
                "of the disease the row states"
            ),
            identity=(
                "evidence_key",
                "stated_disease_id",
                "disease_id",
            ),
        ),
    )

    evidence_key = computed_field(
        propagated_rows.shape.left.extract(
            lambda scored: scored.evidence_key,
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        propagated_rows.shape.left.extract(
            lambda scored: scored.target_id,
        ),
        meaning=Omitted,
    )
    stated_disease_id = computed_field(
        propagated_rows.shape.left.extract(
            lambda scored: scored.disease_id,
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        propagated_rows.shape.right.extract(
            lambda lineage: lineage.ancestor,
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        propagated_rows.shape.left.extract(
            lambda scored: scored.datasource_id,
        ),
        meaning=Omitted,
    )
    score = computed_field(
        propagated_rows.shape.left.extract(
            lambda scored: scored.score,
        ),
        meaning=Omitted,
    )
