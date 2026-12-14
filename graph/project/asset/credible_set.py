"""The pinned validated credible-set index of the release mirror."""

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


class CredibleSet(Asset):

    options = AssetOptions(
        name="credible_set",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the validated credible-set index pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every credible set the pinned validated index states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's validated intermediate, fetched for "
                "this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate" / "validated"
                / "credible_set"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the credible-set source relation: every credible set "
                "the pinned validated index states, exactly as the index "
                "states it.",
                limitations=(
                    Limitation(
                        "A validated intermediate of the release pipeline, "
                        "not a raw input; the raw fine-mapping results that "
                        "produced it and the study index beside it are "
                        "absent from this mirror."
                    ),
                    Limitation(
                        "The index states no confidence class on any row: "
                        "the confidence column is null throughout, and the "
                        "confidence classes the published dataset buckets "
                        "the sets into are an annotation step this mirror "
                        "does not re-run."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet part per file; the "
                    "engine's Parquet reader reads the directory as one "
                    "table."
                ),
                Claim(
                    "One row per credible set; the index states no two rows "
                    "with one identifier."
                ),
            ),
        ),
    )