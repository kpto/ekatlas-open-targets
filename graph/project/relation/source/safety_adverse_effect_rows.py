"""The adverse-effect rows the pinned safety file states."""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.target_safety_tabular import TargetSafetyTabular


class SafetyAdverseEffectRows(SourceRelation[TargetSafetyTabular]):
    options = SourceRelationOptions(
        name="safety_adverse_effect_rows",
        contract=Omitted,
    )

    ensembl_id: Field[str] = field(
        name="ensemblId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the file states for the "
                "adverse effect."
            ),
            null_meaning=(
                "The file states no Ensembl gene identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    symptom: Field[str] = field(
        name="symptom",
        definition=FieldDefinition(
            value=(
                "The adverse symptom the file states for the gene, in the "
                "file's own words."
            ),
            null_meaning="The file states no symptom for this row.",
        ),
        meaning=Omitted,
    )
    effect: Field[str] = field(
        name="effect",
        definition=FieldDefinition(
            value=(
                "The effect direction the file states for the symptom, in "
                "the file's own vocabulary (activation or inhibition "
                "general)."
            ),
            null_meaning="The file states no effect direction for this row.",
        ),
        meaning=Omitted,
    )
