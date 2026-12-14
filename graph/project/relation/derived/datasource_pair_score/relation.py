"""The per-datasource score of each target-disease pair."""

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

from project.modules.aggregate_datasource_pair_score import (
    aggregate_datasource_pair_score,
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

datasource_rows = scored_rows.custom_op(aggregate_datasource_pair_score)


class DatasourcePairScore(DerivedRelation(datasource_rows)):
    options = DerivedRelationOptions(
        name="datasource_pair_score",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per target-disease pair and datasource with "
                    "at least one scored evidence row"
                ),
                identity=(
                    "target_id",
                    "disease_id",
                    "datasource_id",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State each datasource's own score for each "
                    "target-disease pair the scored evidence supports: for "
                    "every pair and datasource at least one scored row "
                    "names, the score that datasource's rows carry to the "
                    "pair under the release's aggregation, so a researcher "
                    "can see which of the declared evidence streams "
                    "implicates a pair and how strongly each alone does.",
                    limitations=(
                        Limitation(
                            "The partition covers the two declared scored "
                            "streams — the IntOGen compendium and the "
                            "Gene2Phenotype panels. The reference's "
                            "per-datasource view covers about twenty "
                            "datasources, so a pair's datasource scores "
                            "here are not the reference's."
                        ),
                        Limitation(
                            "The pair's integrated score is declared "
                            "separately by the overall_pair_score relation: "
                            "this view states each datasource's own score "
                            "and no pair's integrated score — a reader "
                            "asking how strongly the evidence implicates a "
                            "pair as a whole reads the integrated score, "
                            "not this partition."
                        ),
                        Limitation(
                            "A datasource's score here is the datasource's "
                            "own, without the weight multiplication the "
                            "integrated score applies: the reference's "
                            "per-datasource view likewise states "
                            "unweighted scores, and both declared sources "
                            "carry the release maximum weight of 1.0, so "
                            "the choice changes nothing numerically here."
                        ),
                        Limitation(
                            "The score is built under the release's "
                            "per-datasource policy: the pool truncated to "
                            "the top 50 scores — a maximum, the pool is "
                            "truncated from above, and a capped pair "
                            "carries no marker — each kept score weighted "
                            "by the inverse square of its rank and summed, "
                            "divided by MAX_HARMONIC_SUM, "
                            "1.6439345666815597, the harmonic sum of "
                            "1/i^2 over i = 1..1000. The normaliser "
                            "assumes a thousand contributors while the cap "
                            "is fifty, so a perfect triple reaches only "
                            "about 0.989 and the score never reaches 1.0."
                        ),
                        Limitation(
                            "The reference also partitions the aggregation "
                            "by datatype; the datatypeId of that view is "
                            "the release's own per-source assignment — "
                            "somatic_mutation for the compendium, "
                            "genetic_literature for the panels — which "
                            "the pinned sources do not state, so no "
                            "per-datatype view is declared here; with "
                            "exactly one datatype per source, that "
                            "partition would add nothing to this one."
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
                            "probability; absence of a triple states "
                            "nothing about the pair."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one target-disease-datasource triple "
                        "naming the datasource's own score and the count "
                        "of scored rows the score was built from; no two "
                        "rows share one triple."
                    ),
                ),
            ),
        ),
    )

    target_id = computed_field(
        datasource_rows.shape.target_id,
        definition=FieldDefinition(
            "The Ensembl gene identifier the pair's target resolves to.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        datasource_rows.shape.disease_id,
        definition=FieldDefinition(
            "The disease CURIE the pair's disease resolves to.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        datasource_rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource the scored evidence states for the rows the "
            "score was built from.",
        ),
        meaning=Omitted,
    )
    score = computed_field(
        datasource_rows.shape.score,
        definition=FieldDefinition(
            "The datasource's own score for the pair.",
        ),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        datasource_rows.shape.evidence_count,
        definition=FieldDefinition(
            "The count of scored evidence rows the datasource's score "
            "was built from.",
        ),
        meaning=Omitted,
    )
