"""The AlphaMissense prediction the platform selects per variant."""

from ekatlas import (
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
)

from project.modules.select_alpha_missense_prediction import (
    select_alpha_missense_prediction,
)
from project.relation.derived.alpha_missense_predictions.relation import (
    AlphaMissensePredictions,
)

selection_rows = AlphaMissensePredictions.row_source().custom_op(
    select_alpha_missense_prediction,
)


class AlphaMissenseSelectedPredictions(
    DerivedRelation(selection_rows),
):
    options = DerivedRelationOptions(
        name="alpha_missense_selected_predictions",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per variant coordinate composition the "
                    "AlphaMissense files predict for a variant the index "
                    "names, carrying the selected prediction"
                ),
                identity=("variant_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the AlphaMissense prediction the platform "
                    "selects for each variant the pinned files predict "
                    "within the index: of the predictions the files state "
                    "for one variant, the maximum pathogenicity score — "
                    "the adverse side is a maximum — with the "
                    "classification and the transcript the selection "
                    "named.",
                    limitations=(
                        Limitation(
                            "Where both files state one (variant, "
                            "transcript), the canonical file's prediction "
                            "stands; where scores tie across transcripts, "
                            "the canonical file precedes the isoform file "
                            "and the transcript identifier breaks the rest "
                            "in text order. The release breaks ties by "
                            "VEP transcript consequence rank, which this "
                            "mirror does not state, so the selected "
                            "transcript may differ from the release's for "
                            "equal scores."
                        ),
                        Limitation(
                            "The relation carries the raw score; the "
                            "release also maps each method's score onto "
                            "one [-1, 1] scale with its own constants, "
                            "and the shared scale across methods is not a "
                            "comparability claim. No normalisation is "
                            "stated here."
                        ),
                        Limitation(
                            "A variant the files do not predict carries "
                            "no row here; absence states nothing about "
                            "the variant's pathogenicity."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one variant coordinate composition "
                        "naming the selected prediction; no two rows "
                        "share one variant."
                    ),
                ),
            ),
        ),
    )

    variant_id = computed_field(
        selection_rows.shape.variant_id,
        definition=FieldDefinition(
            "The coordinate composition the files state as chromosome, "
            "position, reference and alternate allele joined by "
            "underscores, in the naming the variant index uses.",
        ),
        meaning=Omitted,
    )
    transcript_id = computed_field(
        selection_rows.shape.transcript_id,
        definition=FieldDefinition(
            "The Ensembl transcript identifier the selected prediction "
            "came from, with its version suffix.",
        ),
        meaning=Omitted,
    )
    am_pathogenicity = computed_field(
        selection_rows.shape.am_pathogenicity,
        definition=FieldDefinition(
            "The maximum pathogenicity score the files state for the "
            "variant, in [0, 1]: higher means more likely pathogenic.",
        ),
        meaning=Omitted,
    )
    am_class = computed_field(
        selection_rows.shape.am_class,
        definition=FieldDefinition(
            "The AlphaMissense classification of the selected prediction: "
            "likely_pathogenic, ambiguous or likely_benign.",
        ),
        meaning=Omitted,
    )
