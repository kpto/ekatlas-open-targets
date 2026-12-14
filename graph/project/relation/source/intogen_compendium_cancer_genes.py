"""The driver-gene entries the pinned IntOGen compendium states.

The compendium states no row identity of its own, so this relation states no
contract; the driver-evidence relation that declares the composition it keys
on carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.intogen import Intogen


class IntogenCompendiumCancerGenes(SourceRelation[Intogen]):
    options = SourceRelationOptions(
        name="intogen_compendium_cancer_genes",
        contract=Omitted,
    )

    symbol: Field[str] = field(
        name="SYMBOL",
        definition=FieldDefinition(
            value="The gene symbol the compendium states for the entry.",
            null_meaning="The compendium states no gene symbol for this row.",
        ),
        meaning=Omitted,
    )
    transcript: Field[str] = field(
        name="TRANSCRIPT",
        definition=FieldDefinition(
            value=(
                "The transcript the compendium states the entry against."
            ),
            null_meaning=(
                "The compendium states no transcript for this row."
            ),
        ),
        meaning=Omitted,
    )
    cohort: Field[str] = field(
        name="COHORT",
        definition=FieldDefinition(
            value="The cohort short name the compendium states for the entry.",
            null_meaning="The compendium states no cohort for this row.",
        ),
        meaning=Omitted,
    )
    cancer_type: Field[str] = field(
        name="CANCER_TYPE",
        definition=FieldDefinition(
            value=(
                "The cancer type acronym the compendium states for the "
                "entry."
            ),
            null_meaning=(
                "The compendium states no cancer type for this row."
            ),
        ),
        meaning=Omitted,
    )
    methods: Field[str] = field(
        name="METHODS",
        definition=FieldDefinition(
            value=(
                "The driver-detection methods the compendium reports for "
                "the entry, as one comma-joined text."
            ),
            null_meaning=(
                "The compendium states no driver-detection method for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    mutations: Field[int] = field(
        name="MUTATIONS",
        definition=FieldDefinition(
            value="The mutation count the compendium states for the entry.",
            null_meaning="The compendium states no mutation count for this row.",
        ),
        meaning=Omitted,
    )
    samples: Field[float] = field(
        name="SAMPLES",
        definition=FieldDefinition(
            value=(
                "The sample count the compendium states for the entry, "
                "beside the cohort total it states in total_samples."
            ),
            null_meaning="The compendium states no sample count for this row.",
        ),
        meaning=Omitted,
    )
    percent_samples_cohort: Field[float] = field(
        name="%_SAMPLES_COHORT",
        definition=FieldDefinition(
            value=(
                "The share of the cohort the stated sample count "
                "represents, as the file states it."
            ),
            null_meaning=(
                "The compendium states no cohort share for this row."
            ),
        ),
        meaning=Omitted,
    )
    qvalue_combination: Field[float] = field(
        name="QVALUE_COMBINATION",
        definition=FieldDefinition(
            value=(
                "The combined q-value the compendium states for the entry."
            ),
            null_meaning=(
                "The compendium states no combined q-value for this row."
            ),
        ),
        meaning=Omitted,
    )
    role: Field[str] = field(
        name="ROLE",
        definition=FieldDefinition(
            value=(
                "The driver-detection role the compendium states for the "
                "entry, in the compendium's own vocabulary."
            ),
            null_meaning="The compendium states no role for this row.",
        ),
        meaning=Omitted,
    )
    is_driver: Field[bool] = field(
        name="IS_DRIVER",
        definition=FieldDefinition(
            value="Whether the compendium states the entry as a driver.",
            null_meaning=(
                "The compendium states no driver flag for this row."
            ),
        ),
        meaning=Omitted,
    )
    total_samples: Field[int] = field(
        name="TOTAL_SAMPLES",
        definition=FieldDefinition(
            value=(
                "The cohort's sample total as the compendium states it for "
                "the entry."
            ),
            null_meaning=(
                "The compendium states no cohort total for this row."
            ),
        ),
        meaning=Omitted,
    )
