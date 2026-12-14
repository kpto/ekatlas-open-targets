"""The integrated score of each pair under the disease lineages."""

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
    computed_field,
)

from project.modules.aggregate_pair_score import aggregate_pair_score
from project.relation.derived.indirect_pair_score._stage import (
    PropagatedScoredEvidence,
)

aggregate_rows = PropagatedScoredEvidence.row_source().custom_op(
    aggregate_pair_score,
)


class IndirectPairScore(DerivedRelation(aggregate_rows)):
    options = DerivedRelationOptions(
        name="indirect_pair_score",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per target-disease pair with at least one "
                    "propagated evidence row"
                ),
                identity=("target_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the integrated score of each target-disease "
                    "pair under the disease lineages: a pair's score when "
                    "every scored evidence row about the disease itself "
                    "or about any namespace disease below it also scores "
                    "the pair, for a researcher asking which targets the "
                    "platform implicates at a disease's broader levels.",
                    limitations=(
                        Limitation(
                            "Propagation runs upward only: evidence about "
                            "a specific disease scores the diseases above "
                            "it, never the diseases below — a target "
                            "associated with a broader disease is not "
                            "thereby associated with the diseases beneath "
                            "it. An ancestor's score blends its own "
                            "evidence with everything propagated from "
                            "below, and nothing marks which rows are "
                            "which; the reference's indirect scores carry "
                            "the same blend."
                        ),
                        Limitation(
                            "The lineages are the disease_ancestor_closure "
                            "relation's: is_a edges within the namespace's "
                            "surviving terms, the disease itself included; "
                            "where the namespace narrows a lineage — a "
                            "superseded or absent ancestor — every pair's "
                            "propagation shortens accordingly."
                        ),
                        Limitation(
                            "The propagation covers the two declared "
                            "evidence streams — IntOGen and "
                            "Gene2Phenotype — with the disease identities "
                            "those sources state; the reference's indirect "
                            "view aggregates about twenty datasources and "
                            "states 11,684,065 pair rows against the "
                            "4,367,603 of its direct view, a coverage "
                            "shortfall a consumer must be told."
                        ),
                        Limitation(
                            "The aggregation is the same policy the "
                            "integrated score declares: per datasource "
                            "the pool is truncated to the top 50 scores — "
                            "a maximum, the pool is truncated from above, "
                            "and a capped pair carries no marker — each "
                            "kept score weighted by the inverse square of "
                            "its rank, summed and divided by "
                            "MAX_HARMONIC_SUM, then re-aggregated across "
                            "datasources at the release maximum weight of "
                            "1.0 for both declared sources."
                        ),
                        Limitation(
                            "The scored evidence states no dates, so "
                            "nothing here windows, decays or timeseries "
                            "the scores; the release's yearly windows and "
                            "novelty have nothing to consume."
                        ),
                        Limitation(
                            "The score is a ranking signal within a "
                            "release, not a confidence measure or a "
                            "probability; absence of a pair states "
                            "nothing about the pair."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one target-disease pair naming the "
                        "pair's integrated score under the lineages and "
                        "the count of propagated evidence rows the score "
                        "was built from; no two rows share one pair."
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
            "The disease CURIE the pair resolves to: the disease the "
            "evidence stated, or a namespace disease above it.",
        ),
        meaning=Omitted,
    )
    score = computed_field(
        aggregate_rows.shape.score,
        definition=FieldDefinition(
            "The pair's integrated score under the disease lineages.",
        ),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        aggregate_rows.shape.evidence_count,
        definition=FieldDefinition(
            "The count of propagated evidence rows the pair's score was "
            "built from.",
        ),
        meaning=Omitted,
    )
