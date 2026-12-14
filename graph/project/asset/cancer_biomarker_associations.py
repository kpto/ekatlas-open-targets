"""The pinned cancer biomarker associations file of the release mirror."""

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


class CancerBiomarkerAssociations(Asset):

    options = AssetOptions(
        name="cancer_biomarker_associations",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the cancer biomarker associations file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every biomarker association the pinned file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the cancer biomarker associations download fetched for "
                "this release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "cancerbiomarkers"
            ),
            format="csv",
            members={
                "cancer_biomarker_associations": "associations.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the cancer biomarker associations source relation: "
                "every biomarker association the pinned file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the associations download; it "
                        "does not state current content, and the directory's "
                        "diseases.jsonl and sources.jsonl reference files "
                        "back no relation here."
                    ),
                    Limitation(
                        "The file states list-shaped columns — the drugs and "
                        "the tumour types — as JSON-ish text inside cells; "
                        "splitting them is not performed here."
                    ),
                    Limitation(
                        "The file's other columns — the drug family, the "
                        "TCGI flag, the cDNA and gDNA coordinates, the "
                        "individual-mutation, info, region and strand "
                        "fields and the trailing primary-tumour-type "
                        "column — back no relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is tab-separated with a header row; the "
                    "engine's CSV reader decodes it by the file's own header "
                    "names."
                ),
                Claim(
                    "The file states no row identifier, and rows repeat "
                    "verbatim: its 1,442 rows state 1,441 distinct rows."
                ),
            ),
        ),
    )