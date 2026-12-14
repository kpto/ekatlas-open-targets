"""The stop-reason classifications the pinned AACT file states."""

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

from project.asset.aact_stop_reasons import AactStopReasons


class AactStopReasonClassifications(SourceRelation[AactStopReasons]):
    options = SourceRelationOptions(
        name="aact_stop_reasons",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct trial stop-reason text the "
                    "pinned classification file states"
                ),
                identity=("text_sha256",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the AACT provider's stop-reason classification "
                    "layer: every distinct stop-reason text the pinned "
                    "file classifies, with the categories the "
                    "classification model assigns to it.",
                    limitations=(
                        Limitation(
                            "The categories are a model's output at its "
                            "pinned revision, not a curated vocabulary, "
                            "and the file states no trial identifier: "
                            "without the trial registry — staged only as "
                            "an undecoded PostgreSQL dump — the "
                            "categories attach to no trial in this slice, "
                            "and no binding here carries them to a "
                            "report."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one distinct stop-reason text; no two "
                        "rows share the stated text hash."
                    ),
                ),
            ),
        ),
    )

    text: Field[str] = field(
        name="text",
        definition=FieldDefinition(
            value="The stop-reason text the file states for the row.",
            null_meaning="The file states no stop-reason text.",
        ),
        meaning=Omitted,
    )
    text_sha256: Field[str] = field(
        name="text_sha256",
        definition=FieldDefinition(
            value=(
                "The SHA-256 hash of the stop-reason text, the key the "
                "file states for the row."
            ),
            null_meaning="The file states no text hash.",
        ),
        meaning=Omitted,
    )
    categories: Field[Array[str]] = field(
        name="categories",
        definition=FieldDefinition(
            value=(
                "The stop-reason categories the classification model "
                "assigned to the text."
            ),
            null_meaning="The classification states no categories.",
        ),
        meaning=Omitted,
    )
