"""The pinned literature mechanism-of-action extraction of the release mirror."""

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


class LiteratureMechanismOfAction(Asset):

    options = AssetOptions(
        name="literature_mechanism_of_action",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the literature mechanism-of-action extraction pinned for "
                "the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every literature mechanism statement the pinned extraction "
                "states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release's literature mechanism-of-action extraction, "
                "staged in the input mirror for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "drug_mechanism_of_action"
                / "literature_moa" / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the mechanism-statement source relation the drug "
                "slice reads: the literature mechanism statements the "
                "pinned extraction states, exactly as the extraction states "
                "them.",
                limitations=(
                    Limitation(
                        "A literature extraction staged by the release "
                        "pipeline, not a curated mechanism registry; the "
                        "statements it extracted are not re-mined here."
                    ),
                    Limitation(
                        "The extraction's target, evidence and confidence "
                        "fields back no relation here; the slice reads only "
                        "the drug accession."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per literature mechanism statement the "
                    "extraction states; the drug is named by the accession "
                    "the extraction gives it."
                ),
            ),
        ),
    )