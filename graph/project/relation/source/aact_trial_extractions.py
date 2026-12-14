"""The trial extractions the pinned AACT extraction file states."""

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

from project.asset.aact_trial_extraction import AactTrialExtraction


class AactTrialExtractions(SourceRelation[AactTrialExtraction]):
    options = SourceRelationOptions(
        name="aact_trial_extractions",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per trial the pinned AACT trial-text "
                    "extraction states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the AACT provider's extraction layer: every "
                    "trial the pinned extraction file processed, with the "
                    "drug intent the extraction assigned to the trial's "
                    "text, the confidence it gives that assignment, and "
                    "the population conditions it stated.",
                    limitations=(
                        Limitation(
                            "The release's AACT report rows (172,433) "
                            "postdate registry loading, link building and "
                            "filtering this slice does not re-run; this "
                            "relation states every extraction the file "
                            "states (239,208), and the two counts agree on "
                            "no verified basis."
                        ),
                        Limitation(
                            "The extraction is a model's reading of trial "
                            "text: the intent and confidence are the "
                            "model's at its pinned revision, and the "
                            "file's nested link arrays back no relation "
                            "here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one trial's extraction; no two rows "
                        "share the trial identifier."
                    ),
                ),
            ),
        ),
    )

    trial_id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value=(
                "The ClinicalTrials.gov trial identifier the extraction "
                "states for the row; the extraction's own key."
            ),
            null_meaning="The extraction states no trial identifier.",
        ),
        meaning=Omitted,
    )
    drug_intent: Field[str] = field(
        name="drug_intent",
        definition=FieldDefinition(
            value=(
                "The drug-intent label the extraction model assigned to "
                "the trial's text, in the model's own vocabulary."
            ),
            null_meaning="The extraction states no drug intent.",
        ),
        meaning=Omitted,
    )
    drug_intent_confidence: Field[float] = field(
        name="drug_intent_confidence",
        definition=FieldDefinition(
            value=(
                "The confidence the extraction model gives its "
                "drug-intent assignment, as the model's own score."
            ),
            null_meaning="The extraction states no confidence.",
        ),
        meaning=Omitted,
    )
    population_conditions: Field[Array[str]] = field(
        name="population_conditions",
        definition=FieldDefinition(
            value=(
                "The population conditions the extraction stated for the "
                "trial's text."
            ),
            null_meaning="The extraction states no population conditions.",
        ),
        meaning=Omitted,
    )
