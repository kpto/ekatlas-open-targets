"""The pinned validated credible-set variant index of the release mirror."""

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


class CredibleSetVariant(Asset):

    options = AssetOptions(
        name="credible_set_variant",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the validated credible-set variant index pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every credible-set variant member row the pinned index "
                "states"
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
                / "credible_set_variant"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the variant index's credible-set source relation: the "
                "variant identifiers the pinned credible-set variant index "
                "states, exactly as the index states them.",
                limitations=(
                    Limitation(
                        "A validated intermediate of the release pipeline, "
                        "not a raw input; the study assets that produced it "
                        "are absent from this mirror."
                    ),
                    Limitation(
                        "The index's statistical fields back no relation "
                        "here; the slice reads only the variant identifier."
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
                    "One row per credible-set variant member; a member row "
                    "repeats the identifier of a variant that several "
                    "credible sets carry."
                ),
            ),
        ),
    )