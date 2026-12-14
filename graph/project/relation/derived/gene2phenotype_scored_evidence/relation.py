"""The Gene2Phenotype entries resolved to platform identities and scored."""

from ekatlas import (
    DEFAULT_OPERATIONS,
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
    value_expression,
)
from ekatlas.distribution.languages.expressions import Operation
from ekatlas.distribution.languages.expressions.model.public import Selection

from project.expression.confidence_score import confidence_score
from project.relation.derived.gene2phenotype_disease_resolution.relation import (
    Gene2PhenotypeDiseaseResolution,
)
from project.relation.derived.gene2phenotype_scored_evidence._stage import (
    Gene2PhenotypeResolvedEvidence,
)

drop_null_score: Operation[[Selection[float | None]], float] = Operation(
    DEFAULT_OPERATIONS["drop_null"],
)

scored_rows = Gene2PhenotypeResolvedEvidence.row_source().join(
    Gene2PhenotypeDiseaseResolution.row_source(),
    on=lambda resolved, disease: (
        resolved.g2p_id,
        disease.g2p_id,
    ),
    how="inner",
)


class Gene2PhenotypeScoredEvidence(DerivedRelation(scored_rows)):
    options = DerivedRelationOptions(
        name="gene2phenotype_scored_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per Gene2Phenotype entry and disease CURIE its "
                    "stated disease resolves to, whose gene symbol resolves "
                    "within the platform's identities"
                ),
                identity=("evidence_key", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Gene2Phenotype panels' scored evidence: every "
                    "curation entry whose gene symbol resolves to a gene of "
                    "the platform's universe and whose stated disease "
                    "resolves to a disease of the namespace, with the "
                    "bounded ranking score the platform's score policy gives "
                    "the entry's stated confidence category.",
                    limitations=(
                        Limitation(
                            "An entry whose stated disease resolves to "
                            "several CURIEs contributes one row per CURIE; "
                            "the score is the entry's, repeated, and no "
                            "ranking among the CURIEs is stated."
                        ),
                        Limitation(
                            "The score maps the curation's confidence "
                            "category onto the platform's declared score "
                            "map: definitive, \"both RD and IF\" and strong "
                            "categories score 1.0, moderate 0.5 and limited "
                            "0.01. The category order is the release's "
                            "policy, not a measurement, and the map is a "
                            "ranking policy, not a probability."
                        ),
                        Limitation(
                            "The curation's disputed and refuted categories "
                            "the score map does not state; those entries "
                            "are not support and are excluded, as a blank "
                            "score is not a zero. The release's own "
                            "aggregation keeps only positive scores; every "
                            "mapped category scores above zero."
                        ),
                        Limitation(
                            "The curation states no evidence date the "
                            "slice consumes, so nothing here dates the "
                            "entries; the release's yearly windows and "
                            "novelty are outside this slice."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one entry and one resolved disease CURIE "
                        "carrying the entry's confidence score; no two rows "
                        "share one entry key and disease CURIE."
                    ),
                    Claim(
                        "Every row carries a score the declared map states "
                        "for the entry's confidence category."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        scored_rows.shape.left.extract(
            lambda resolved: resolved.g2p_id,
        ),
        definition=FieldDefinition(
            "The Gene2Phenotype accession the curation states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        scored_rows.shape.left.extract(
            lambda resolved: resolved.target_id,
        ),
        definition=FieldDefinition(
            "The Ensembl gene identifier the resolution names for the "
            "entry's gene symbol.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        scored_rows.shape.right.extract(
            lambda disease: disease.disease_id,
        ),
        definition=FieldDefinition(
            "The disease CURIE the entry's stated disease resolves to.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        value_expression("gene2phenotype"),
        definition=FieldDefinition(
            "The datasource the scored evidence states: the "
            "Gene2Phenotype panels."
        ),
        meaning=Omitted,
    )
    score = computed_field(
        drop_null_score(
            confidence_score(
                scored_rows.shape.left.extract(
                    lambda resolved: resolved.confidence,
                ),
            ),
        ),
        definition=FieldDefinition(
            "The bounded ranking score the platform's score map gives the "
            "entry's stated confidence category.",
        ),
        meaning=Omitted,
    )
