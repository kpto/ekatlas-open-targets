"""The IntOGen compendium's driver-gene evidence slice."""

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
    Nullable,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.source.intogen_compendium_cancer_genes import (
    IntogenCompendiumCancerGenes,
)

rows = IntogenCompendiumCancerGenes.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class IntogenDriverEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="intogen_driver_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per driver-gene entry the IntOGen compendium "
                    "states for a cohort and cancer type"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the IntOGen compendium's cancer-driver "
                    "evidence: every gene entry the pinned compendium "
                    "states for a cohort and cancer type, with the "
                    "detection methods, q-value, role and sample counts "
                    "the compendium gives it.",
                    limitations=(
                        Limitation(
                            "The compendium states no row identifier: the "
                            "evidence key is the composition this relation "
                            "declares — the gene symbol, cohort and cancer "
                            "type joined by vertical bars — declared here, "
                            "not an accession the source states; a change "
                            "to any part names a different entry."
                        ),
                        Limitation(
                            "The gene is named by the compendium's symbol: "
                            "no Ensembl resolution is performed here, and "
                            "nothing here supplies a platform target "
                            "identity."
                        ),
                        Limitation(
                            "The cancer type is the compendium's own "
                            "acronym: no disease-ontology mapping is "
                            "performed here, and nothing here supplies a "
                            "disease identity."
                        ),
                        Limitation(
                            "The relation states the compendium's own "
                            "combined q-value: rescaling it into a bounded "
                            "ranking score is a separate declaration, and "
                            "the constants such a rescaling would need are "
                            "policy the file does not state."
                        ),
                        Limitation(
                            "The compendium states no direction of effect: "
                            "nothing here supplies one, on the trait or on "
                            "the target."
                        ),
                        Limitation(
                            "The role is stated in the compendium's own "
                            "driver-detection vocabulary; mapping it onto "
                            "sequence-ontology consequence terms conflates "
                            "two vocabularies and is not performed here."
                        ),
                        Limitation(
                            "The sample count the file states is on every "
                            "row below the cohort total it states beside "
                            "it: a single count published under both a "
                            "mutated-sample and a tested-sample name adopts "
                            "meanings the file does not state for that "
                            "column."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene entry for one cohort and "
                        "cancer type; no two rows share the gene symbol, "
                        "cohort and cancer type composition."
                    ),
                    Claim(
                        "Every row the pinned compendium states carries the "
                        "driver flag true."
                    ),
                    Claim(
                        "The share column states the sample count over the "
                        "cohort total on every row."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.symbol.apply(
            concat,
            value_expression("|"),
            rows.shape.cohort,
            value_expression("|"),
            rows.shape.cancer_type,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the gene symbol, cohort and cancer "
            "type joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        rows.shape.symbol,
        definition=FieldDefinition(
            "The gene symbol the compendium states for the entry.",
        ),
        meaning=Omitted,
    )
    transcript = computed_field(
        rows.shape.transcript,
        definition=FieldDefinition(
            "The transcript the compendium states the entry against.",
        ),
        meaning=Omitted,
    )
    cohort = computed_field(
        rows.shape.cohort,
        definition=FieldDefinition(
            "The cohort short name the compendium states for the entry.",
        ),
        meaning=Omitted,
    )
    cancer_type = computed_field(
        rows.shape.cancer_type,
        definition=FieldDefinition(
            "The cancer type acronym the compendium states for the entry.",
        ),
        meaning=Omitted,
    )
    methods = computed_field(
        rows.shape.methods,
        definition=FieldDefinition(
            "The driver-detection methods the compendium reports for the "
            "entry, as one comma-joined text.",
        ),
        meaning=Omitted,
    )
    mutations = computed_field(
        rows.shape.mutations,
        definition=FieldDefinition(
            "The mutation count the compendium states for the entry.",
        ),
        meaning=Omitted,
    )
    samples = computed_field(
        rows.shape.samples,
        definition=FieldDefinition(
            "The sample count the compendium states for the entry, beside "
            "the cohort total it states in total_samples.",
        ),
        meaning=Omitted,
    )
    percent_samples_cohort = computed_field(
        rows.shape.percent_samples_cohort,
        definition=FieldDefinition(
            "The share of the cohort the stated sample count represents.",
        ),
        meaning=Omitted,
    )
    qvalue_combination = computed_field(
        rows.shape.qvalue_combination,
        definition=FieldDefinition(
            "The combined q-value the compendium states for the entry.",
        ),
        meaning=Omitted,
    )
    role = computed_field(
        rows.shape.role,
        definition=FieldDefinition(
            "The driver-detection role the compendium states for the "
            "entry, in the compendium's own vocabulary.",
        ),
        meaning=Omitted,
    )
    is_driver = computed_field(
        rows.shape.is_driver,
        definition=FieldDefinition(
            "Whether the compendium states the entry as a driver.",
        ),
        meaning=Omitted,
    )
    total_samples = computed_field(
        rows.shape.total_samples,
        definition=FieldDefinition(
            "The cohort's sample total as the compendium states it for the "
            "entry.",
        ),
        meaning=Omitted,
    )
