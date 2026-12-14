"""The drug-name extractions the pinned mined drug-entity file states."""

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

from project.asset.mining_drug_entities import MiningDrugEntities


class MiningDrugEntityExtractions(SourceRelation[MiningDrugEntities]):
    options = SourceRelationOptions(
        name="mining_drug_entities",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per mined label text the pinned drug-entity "
                    "file extracts drugs from"
                ),
                identity=("label",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the mining provider's drug-extraction layer: "
                    "every mined label text the pinned file states, with "
                    "the drug names the extraction models extracted from "
                    "it.",
                    limitations=(
                        Limitation(
                            "The extractions are model output at the "
                            "pinned revisions, not a curated synonym "
                            "table, and the file states no study or "
                            "report key: the mining links the release "
                            "builds from these extractions are not "
                            "re-derived here, and no binding carries the "
                            "extractions to a report."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one mined label text; no two rows "
                        "share the stated label."
                    ),
                ),
            ),
        ),
    )

    label: Field[str] = field(
        name="label",
        definition=FieldDefinition(
            value=(
                "The mined label text the file states for the row; the "
                "file's own key for the row."
            ),
            null_meaning="The file states no label text.",
        ),
        meaning=Omitted,
    )
    extracted_drugs: Field[Array[str]] = field(
        name="extracted_drugs",
        definition=FieldDefinition(
            value=(
                "The drug names the extraction models extracted from the "
                "label text."
            ),
            null_meaning="The extraction states no drug names.",
        ),
        meaning=Omitted,
    )
