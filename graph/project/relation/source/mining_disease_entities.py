"""The disease-name extractions the pinned mined disease-entity file states."""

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

from project.asset.mining_disease_entities import MiningDiseaseEntities


class MiningDiseaseEntityExtractions(SourceRelation[MiningDiseaseEntities]):
    options = SourceRelationOptions(
        name="mining_disease_entities",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per mined label text the pinned "
                    "disease-entity file extracts diseases from"
                ),
                identity=("text",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the mining provider's disease-extraction "
                    "layer: every mined label text the pinned file "
                    "states, with the disease names the extraction model "
                    "extracted from it.",
                    limitations=(
                        Limitation(
                            "The extractions are model output at the "
                            "pinned revision, not a curated vocabulary, "
                            "and the file states no study or report key: "
                            "the mining links the release builds from "
                            "these extractions are not re-derived here, "
                            "and no binding carries the extractions to a "
                            "report."
                        ),
                        Limitation(
                            "The file states one row whose text is empty "
                            "and which extracts no disease; the decoder "
                            "preserves the row as the file states it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one mined label text; no two rows "
                        "share the stated text."
                    ),
                ),
            ),
        ),
    )

    text: Field[str] = field(
        name="text",
        definition=FieldDefinition(
            value=(
                "The mined label text the file states for the row; the "
                "file's own key for the row."
            ),
            null_meaning="The file states no label text.",
        ),
        meaning=Omitted,
    )
    extracted_diseases: Field[Array[str]] = field(
        name="extracted_diseases",
        definition=FieldDefinition(
            value=(
                "The disease names the extraction model extracted from "
                "the label text."
            ),
            null_meaning="The extraction states no disease names.",
        ),
        meaning=Omitted,
    )
