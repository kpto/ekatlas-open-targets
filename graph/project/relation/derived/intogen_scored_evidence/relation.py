"""The IntOGen compendium's entries resolved to platform identities and scored."""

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

from project.expression.log10_rescaled_score import log10_rescaled_score
from project.relation.derived.cancer_type_disease_resolution.relation import (
    CancerTypeDiseaseResolution,
)
from project.relation.derived.intogen_scored_evidence._stage import (
    IntogenResolvedEvidence,
)

drop_null_score: Operation[[Selection[float | None]], float] = Operation(
    DEFAULT_OPERATIONS["drop_null"],
)

scored_rows = IntogenResolvedEvidence.row_source().join(
    CancerTypeDiseaseResolution.row_source(),
    on=lambda resolved, cancer: (
        resolved.cancer_type,
        cancer.cancer_type,
    ),
    how="inner",
)


class IntogenScoredEvidence(DerivedRelation(scored_rows)):
    options = DerivedRelationOptions(
        name="intogen_scored_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per driver-gene entry the IntOGen compendium "
                    "states whose gene symbol and cancer type both resolve "
                    "within the platform's identities"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the IntOGen compendium's scored evidence: every "
                    "entry the pinned compendium states whose gene symbol "
                    "resolves to a gene of the platform's universe and whose "
                    "cancer type resolves to a disease of the namespace, "
                    "with the bounded ranking score the platform's score "
                    "policy gives the entry's combined q-value.",
                    limitations=(
                        Limitation(
                            "An entry whose symbol the gene catalogue does "
                            "not resolve, or whose cancer type the curated "
                            "mapping does not resolve, is outside this "
                            "relation: the pinned compendium states one "
                            "such entry and 263 rows across 19 acronyms "
                            "the mapping omits."
                        ),
                        Limitation(
                            "The score is the release's rescaling of the "
                            "compendium's combined q-value: a floor of 0.25, "
                            "a weak reference point of 0.1 and a strong "
                            "reference point of 1e-10, linear in log10 "
                            "space and clamped to [0.25, 1.0]; a "
                            "non-positive q-value saturates to 1.0. The "
                            "rescaling is a ranking policy, not a "
                            "probability, and the compendium states no "
                            "uncertainty beyond the q-value itself."
                        ),
                        Limitation(
                            "The release's aggregation keeps only positive "
                            "scores and does not count a blank score as "
                            "support; the pinned compendium states every "
                            "q-value positive, so the positive-score filter "
                            "excludes no row of this source here."
                        ),
                        Limitation(
                            "The compendium states no evidence date, so "
                            "nothing here dates the entries; the release's "
                            "yearly windows and novelty are outside this "
                            "slice."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one compendium entry resolved to one "
                        "Ensembl gene and one disease CURIE; no two rows "
                        "share one evidence key."
                    ),
                    Claim(
                        "Every row carries a score within the rescaling's "
                        "bounds, 0.25 and 1.0."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        scored_rows.shape.left.extract(
            lambda resolved: resolved.evidence_key,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the gene symbol, cohort and cancer "
            "type joined by vertical bars.",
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
            lambda cancer: cancer.disease_id,
        ),
        definition=FieldDefinition(
            "The disease CURIE the curated mapping names for the entry's "
            "cancer type.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        value_expression("intogen"),
        definition=FieldDefinition(
            "The datasource the scored evidence states: the IntOGen "
            "compendium."
        ),
        meaning=Omitted,
    )
    score = computed_field(
        drop_null_score(
            log10_rescaled_score(
                scored_rows.shape.left.extract(
                    lambda resolved: resolved.qvalue_combination,
                ),
                # The release's rescale policy for the compendium's combined
                # q-value: the score floors at 0.25, the weak reference
                # point is a q-value of 0.1 and the strong reference point
                # is 1e-10.
                value_expression(0.25),
                value_expression(0.1),
                value_expression(1e-10),
            ),
        ),
        definition=FieldDefinition(
            "The bounded ranking score the platform's score policy gives "
            "the entry's combined q-value.",
        ),
        meaning=Omitted,
    )
