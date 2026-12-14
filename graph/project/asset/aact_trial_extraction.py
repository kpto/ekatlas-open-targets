"""The pinned AACT trial-text extraction of the release mirror."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)


class AactTrialExtraction(Asset):

    options = AssetOptions(
        name="aact_trial_extraction",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the AACT trial-text extraction pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every trial extraction the pinned file states"
            ),
            authority=AssetAuthority.INFERRED,
            basis=(
                "the release's trial-text extraction pipeline, staged in "
                "the input mirror for this release with the model "
                "revision it pinned"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report"
                / "aact_trial_extraction_v2"
                / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the trial-extraction source relation the clinical "
                "family reads: the per-trial extraction statements the "
                "pinned file makes about ClinicalTrials.gov trial text, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A model's reading of trial text staged by the "
                        "release pipeline, not the trial registry itself: "
                        "the registry's own metadata — title, sponsor, "
                        "phase, dates and status — is not restated here, "
                        "and the mirror stages the registry only as a "
                        "2.5GB PostgreSQL dump this slice does not decode."
                    ),
                    Limitation(
                        "The file's nested link arrays — the drug and "
                        "indication links the extraction mined from the "
                        "trial text, with their confidences and evidence "
                        "quotes — back no relation in this slice; the "
                        "release's link-building and filtering over them "
                        "are not re-derived here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per trial the extraction processed, keyed by "
                    "the trial identifier the file states; the file states "
                    "239,208 such rows."
                ),
            ),
        ),
    )
