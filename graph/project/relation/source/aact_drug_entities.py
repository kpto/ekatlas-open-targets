"""The drug-name normalisations the pinned AACT drug-entity file states."""

from ekatlas import (
    Array,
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

from project.asset.aact_drug_entities import AactDrugEntities


class AactDrugEntityNormalisations(SourceRelation[AactDrugEntities]):
    options = SourceRelationOptions(
        name="aact_drug_entities",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per AACT drug label the pinned drug-entity "
                    "file normalises"
                ),
                identity=("label",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the AACT provider's drug-name normalisation "
                    "layer: every drug label the pinned file normalises, "
                    "with the drug-name forms the extraction models "
                    "extracted from it.",
                    limitations=(
                        Limitation(
                            "The normalisations are model output at the "
                            "pinned revisions, not a curated synonym "
                            "table, and the file states no trial, study "
                            "or molecule key: nothing here attaches the "
                            "normalisations to trials, studies or "
                            "molecules, and no binding carries them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one drug label; no two rows share the "
                        "stated label."
                    ),
                ),
            ),
        ),
    )

    label: Field[str] = field(
        name="label",
        definition=FieldDefinition(
            value=(
                "The drug label the file normalises; the file's own key "
                "for the row."
            ),
            null_meaning="The file states no label.",
        ),
        meaning=Omitted,
    )
    extracted_drugs: Field[Array[str]] = field(
        name="extracted_drugs",
        definition=FieldDefinition(
            value=(
                "The drug-name forms the extraction models extracted "
                "from the label."
            ),
            null_meaning="The extraction states no drug-name forms.",
        ),
        meaning=Omitted,
    )
