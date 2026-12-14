"""The trial-text mechanism statements the pinned AACT extraction states.

The extraction states no row identity and names drugs by trial text only, so
this relation states no contract; the candidate relation the release
pipeline's own resolution feeds carries the accession-side contract.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.aact_mechanism_of_action import AactMechanismOfAction


class AactEvidence(Struct):
    nct_id: Field[str] = field(
        name="nctId",
        definition=FieldDefinition(
            value=(
                "The trial registry identifier the evidence entry names as "
                "the statement's trial."
            ),
            null_meaning="The evidence entry names no trial.",
        ),
        meaning=Omitted,
    )
    quote: Field[str] = field(
        name="quote",
        definition=FieldDefinition(
            value="The trial text the extraction quotes as evidence.",
            null_meaning="The evidence entry quotes no trial text.",
        ),
        meaning=Omitted,
    )


class AactMechanismStatements(SourceRelation[AactMechanismOfAction]):
    options = SourceRelationOptions(
        name="aact_mechanism_statements",
        contract=Omitted,
    )

    drug_name: Field[str] = field(
        name="drugName",
        definition=FieldDefinition(
            value=(
                "The trial drug name the extraction states for the "
                "statement's drug, as the trial text gives it."
            ),
            null_meaning="The extraction states no drug name.",
        ),
        meaning=Omitted,
    )
    nct_ids: Field[Array[str]] = field(
        name="nctIds",
        definition=FieldDefinition(
            value=(
                "The trial registry identifiers the extraction states for "
                "the statement's drug."
            ),
            null_meaning="The extraction states no trial for the drug.",
        ),
        meaning=Omitted,
    )
    target_from_source: Field[str] = field(
        name="targetFromSource",
        definition=FieldDefinition(
            value=(
                "The target text the trial text states for the mechanism."
            ),
            null_meaning="The trial text states no target.",
        ),
        meaning=Omitted,
    )
    target_symbol_suggestions: Field[Array[str]] = field(
        name="targetSymbolSuggestion",
        definition=FieldDefinition(
            value=(
                "The gene symbol suggestions the extraction offers for the "
                "stated target."
            ),
            null_meaning=(
                "The extraction offers no gene symbol suggestion."
            ),
        ),
        meaning=Omitted,
    )
    acts_on_receptor: Field[bool] = field(
        name="actsOnReceptor",
        definition=FieldDefinition(
            value=(
                "Whether the extraction states the drug acts on a receptor."
            ),
            null_meaning="The extraction states no receptor judgement.",
        ),
        meaning=Omitted,
    )
    target_type: Field[str] = field(
        name="targetType",
        definition=FieldDefinition(
            value=(
                "The target-type label the extraction states for the "
                "mechanism."
            ),
            null_meaning="The extraction states no target type.",
        ),
        meaning=Omitted,
    )
    action_type: Field[str] = field(
        name="actionType",
        definition=FieldDefinition(
            value=(
                "The action-type label the extraction states for the "
                "mechanism."
            ),
            null_meaning="The extraction states no action type.",
        ),
        meaning=Omitted,
    )
    mechanism_of_action: Field[str] = field(
        name="mechanismOfAction",
        definition=FieldDefinition(
            value=(
                "The mechanism text the extraction states for the drug."
            ),
            null_meaning="The extraction states no mechanism text.",
        ),
        meaning=Omitted,
    )
    mechanism_relation: Field[str] = field(
        name="relation",
        definition=FieldDefinition(
            value=(
                "The relation label the extraction states between drug and "
                "mechanism."
            ),
            null_meaning="The extraction states no relation label.",
        ),
        meaning=Omitted,
    )
    statement_type: Field[str] = field(
        name="statementType",
        definition=FieldDefinition(
            value=(
                "The statement-type label the extraction gives the "
                "statement."
            ),
            null_meaning="The extraction gives no statement type.",
        ),
        meaning=Omitted,
    )
    confidence: Field[float] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The confidence the extraction assigns the statement."
            ),
            null_meaning="The extraction assigns no confidence.",
        ),
        meaning=Omitted,
    )
    effect_wording: Field[bool] = field(
        name="effect_wording",
        definition=FieldDefinition(
            value=(
                "Whether the extraction states the mechanism with effect "
                "wording."
            ),
            null_meaning=(
                "The extraction states no effect-wording judgement."
            ),
        ),
        meaning=Omitted,
    )
    evidence: Field[Array[AactEvidence | None]] = field(
        name="evidence",
        definition=FieldDefinition(
            value=(
                "The evidence entries the extraction states for the "
                "statement, each naming its trial and the trial text it "
                "quotes."
            ),
            null_meaning="The extraction states no evidence entry.",
        ),
        meaning=Omitted,
    )
    is_human_target: Field[bool] = field(
        name="isHumanTarget",
        definition=FieldDefinition(
            value=(
                "Whether the extraction states the target as human."
            ),
            null_meaning="The extraction states no human-target judgement.",
        ),
        meaning=Omitted,
    )
