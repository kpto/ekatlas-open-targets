"""The pinned AACT trial mechanism extraction of the release mirror."""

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


class AactMechanismOfAction(Asset):

    options = AssetOptions(
        name="aact_mechanism_of_action",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the AACT trial mechanism extraction pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every trial-text mechanism statement the pinned extraction "
                "states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release's AACT trial mechanism extraction, staged in "
                "the input mirror for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "drug_mechanism_of_action"
                / "aact_moa" / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the trial-text mechanism source relation the drug "
                "family reads: the mechanism statements the pinned AACT "
                "extraction states about trial drug names, exactly as the "
                "extraction states them.",
                limitations=(
                    Limitation(
                        "A trial-text extraction staged by the release "
                        "pipeline, not a curated mechanism registry; the "
                        "statements it extracted are not re-mined here."
                    ),
                    Limitation(
                        "The extraction names drugs by trial text only and "
                        "states no accession; the accession resolution the "
                        "release pipeline performed on these statements is "
                        "the candidate intermediate's own, not this asset's."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per trial-text mechanism statement the "
                    "extraction states; the drug is named by the trial text "
                    "the extraction gives it."
                ),
            ),
        ),
    )
