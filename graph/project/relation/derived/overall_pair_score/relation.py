"""The integrated score of each target-disease pair across the scored sources."""

from typing import cast

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    RowSource,
    computed_field,
)

from project.modules.aggregate_pair_score import aggregate_pair_score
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

aggregate_rows = scored_rows.custom_op(aggregate_pair_score)


class OverallPairScore(DerivedRelation(aggregate_rows)):
    options = DerivedRelationOptions(
        name="overall_pair_score",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per target-disease pair with at least one "
                    "scored evidence row"
                ),
                identity=("target_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the integrated score of each target-disease "
                    "pair the scored evidence supports: for every pair at "
                    "least one scored row names, the pair's score across "
                    "the declared evidence streams and the count of rows "
                    "the score was built from.",
                    limitations=(
                        Limitation(
                            "The aggregation is the release's own policy, "
                            "with its constants: per datasource the pool "
                            "is truncated to the top 50 scores — a "
                            "maximum, the pool is truncated from above, "
                            "and a capped pair carries no marker — each "
                            "kept score weighted by the inverse square of "
                            "its rank and summed, divided by "
                            "MAX_HARMONIC_SUM, 1.6439345666815597, the "
                            "harmonic sum of 1/i^2 over i = 1..1000. The "
                            "normaliser assumes a thousand contributors "
                            "while the cap is fifty, so a perfect pair "
                            "reaches only about 0.989 and the score never "
                            "reaches 1.0."
                        ),
                        Limitation(
                            "Each datasource score is multiplied by the "
                            "datasource weight before the pair's harmonic "
                            "sum: 1.0 for intogen and 1.0 for "
                            "gene2phenotype, the release's maximum weight "
                            "for both; a higher weight means a stronger "
                            "datasource. A datasource without a stated "
                            "weight contributes nothing, as the release "
                            "inner-joins to its weight table and drops "
                            "the rest silently."
                        ),
                        Limitation(
                            "The pair's score covers only the two declared "
                            "evidence streams; the release's published "
                            "matrices aggregate about twenty datasources, "
                            "so a pair's score here is not the release's "
                            "published score for that pair."
                        ),
                        Limitation(
                            "The release carries a cumulative yearly "
                            "window, a per-year maximum and a novelty "
                            "decay; the scored evidence states no dates "
                            "the slice consumes, so the window collapses "
                            "to the single pool, the maximum is the "
                            "identity, and no timeseries or novelty is "
                            "stated here."
                        ),
                        Limitation(
                            "The score is a ranking signal within a "
                            "release, not a confidence measure or a "
                            "probability; absence of a pair states nothing "
                            "about the pair."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one target-disease pair naming its "
                        "integrated score and the count of scored rows the "
                        "score was built from; no two rows share one pair."
                    ),
                ),
            ),
        ),
    )

    target_id = computed_field(
        aggregate_rows.shape.target_id,
        definition=FieldDefinition(
            "The Ensembl gene identifier the pair's target resolves to.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        aggregate_rows.shape.disease_id,
        definition=FieldDefinition(
            "The disease CURIE the pair's disease resolves to.",
        ),
        meaning=Omitted,
    )
    score = computed_field(
        aggregate_rows.shape.score,
        definition=FieldDefinition(
            "The pair's integrated score across the declared evidence "
            "streams.",
        ),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        aggregate_rows.shape.evidence_count,
        definition=FieldDefinition(
            "The count of scored evidence rows the pair's score was built "
            "from.",
        ),
        meaning=Omitted,
    )
