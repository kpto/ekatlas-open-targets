"""The cohort descriptions the pinned IntOGen cohorts file states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.intogen import Intogen


class IntogenCohorts(SourceRelation[Intogen]):
    options = SourceRelationOptions(
        name="intogen_cohorts",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per cohort the IntOGen cohorts file states"
                ),
                identity=("COHORT",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the IntOGen source relation its cohort "
                    "descriptions: every cohort the pinned cohorts file "
                    "states, with the cancer type, names, reference and "
                    "sample counts the file gives it.",
                    limitations=(
                        Limitation(
                            "The file states no gene-level content: no row "
                            "here names a driver gene, and the sample and "
                            "mutation counts describe the cohort, not any "
                            "gene within it."
                        ),
                        Limitation(
                            "The file's reference text is free text of "
                            "mixed kinds; no relation here resolves it to "
                            "publication identifiers."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The cohort short name the file states is unique "
                        "across its rows."
                    ),
                ),
            ),
        ),
    )

    cohort: Field[str] = field(
        name="COHORT",
        definition=FieldDefinition(
            value="The cohort short name the file states.",
            null_meaning="The file states no cohort name for this row.",
        ),
        meaning=Omitted,
    )
    cancer: Field[str] = field(
        name="CANCER",
        definition=FieldDefinition(
            value="The cancer type acronym the file states for the cohort.",
            null_meaning="The file states no cancer type for this cohort.",
        ),
        meaning=Omitted,
    )
    cancer_name: Field[str] = field(
        name="CANCER_NAME",
        definition=FieldDefinition(
            value="The cancer type name the file states for the cohort.",
            null_meaning="The file states no cancer name for this cohort.",
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        name="SOURCE",
        definition=FieldDefinition(
            value="The data source the file states for the cohort.",
            null_meaning="The file states no data source for this cohort.",
        ),
        meaning=Omitted,
    )
    platform: Field[str] = field(
        name="PLATFORM",
        definition=FieldDefinition(
            value="The sequencing platform the file states for the cohort.",
            null_meaning="The file states no platform for this cohort.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        name="REFERENCE",
        definition=FieldDefinition(
            value=(
                "The reference the file states for the cohort, as free "
                "text of mixed kinds."
            ),
            null_meaning="The file states no reference for this cohort.",
        ),
        meaning=Omitted,
    )
    cohort_type: Field[str] = field(
        name="TYPE",
        definition=FieldDefinition(
            value="The study type the file states for the cohort.",
            null_meaning="The file states no study type for this cohort.",
        ),
        meaning=Omitted,
    )
    treated: Field[str] = field(
        name="TREATED",
        definition=FieldDefinition(
            value="The treatment status the file states for the cohort.",
            null_meaning="The file states no treatment status for this cohort.",
        ),
        meaning=Omitted,
    )
    age: Field[str] = field(
        name="AGE",
        definition=FieldDefinition(
            value="The age group the file states for the cohort.",
            null_meaning="The file states no age group for this cohort.",
        ),
        meaning=Omitted,
    )
    samples: Field[int] = field(
        name="SAMPLES",
        definition=FieldDefinition(
            value=(
                "The cohort's sample count as the cohorts file states it."
            ),
            null_meaning="The file states no sample count for this cohort.",
        ),
        meaning=Omitted,
    )
    mutations: Field[int] = field(
        name="MUTATIONS",
        definition=FieldDefinition(
            value=(
                "The cohort's mutation count as the cohorts file states it."
            ),
            null_meaning="The file states no mutation count for this cohort.",
        ),
        meaning=Omitted,
    )
    cohort_nick: Field[str] = field(
        name="COHORT_NICK",
        definition=FieldDefinition(
            value="The cohort's nickname as the file states it.",
            null_meaning="The file states no nickname for this cohort.",
        ),
        meaning=Omitted,
    )
    cohort_name: Field[str] = field(
        name="COHORT_NAME",
        definition=FieldDefinition(
            value="The cohort's name as the file states it.",
            null_meaning="The file states no cohort name for this cohort.",
        ),
        meaning=Omitted,
    )
    drivers: Field[float] = field(
        name="DRIVERS",
        definition=FieldDefinition(
            value=(
                "The number of driver genes the file states for the cohort."
            ),
            null_meaning=(
                "The file states no driver count for this cohort."
            ),
        ),
        meaning=Omitted,
    )
