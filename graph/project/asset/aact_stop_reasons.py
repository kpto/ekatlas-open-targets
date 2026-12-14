"""The pinned AACT stop-reason classification of the release mirror."""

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


class AactStopReasons(Asset):

    options = AssetOptions(
        name="aact_stop_reasons",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the AACT trial stop-reason classification pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every distinct stop-reason text the pinned file "
                "classifies"
            ),
            authority=AssetAuthority.INFERRED,
            basis=(
                "the release's stop-reason classification model, staged "
                "in the input mirror for this release with the model "
                "revision it pinned"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report"
                / "aact_stop_reasons"
                / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the stop-reason source relation the clinical family "
                "reads: the stop-reason texts the pinned file classifies, "
                "with the categories the classification model assigns, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A model's categorisation of free-text stop "
                        "reasons, not a curated vocabulary: the categories "
                        "are the model's output at the pinned revision and "
                        "carry no validation this mirror states."
                    ),
                    Limitation(
                        "The file keys each text by the text's own hash and "
                        "states no trial identifier: without the trial "
                        "registry — staged only as an undecoded PostgreSQL "
                        "dump — these categories attach to no trial in "
                        "this slice, and no relation here binds them to a "
                        "report."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per distinct stop-reason text, keyed by the "
                    "text hash the file states; the file states 34,418 "
                    "such rows."
                ),
            ),
        ),
    )
