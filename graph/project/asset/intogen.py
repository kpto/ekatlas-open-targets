"""The pinned IntOGen evidence files of the release mirror."""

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


class Intogen(Asset):

    options = AssetOptions(
        name="intogen",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the IntOGen cancer-driver evidence files pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene entry the compendium file states and every "
                "cohort the cohorts file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the IntOGen data files fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "intogen"
            ),
            format="csv",
            members={
                "intogen_compendium_cancer_genes": (
                    "Compendium_Cancer_Genes.tsv"
                ),
                "intogen_cohorts": "cohorts.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the two IntOGen source relations: the driver-gene "
                "entries the compendium states and the cohort descriptions "
                "the cohorts file states, exactly as the files state them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the evidence mirror; it does "
                        "not state current IntOGen content."
                    ),
                    Limitation(
                        "The compendium's domain, cluster and excess-"
                        "mutation columns back no relation here; the slice "
                        "reads the driver statement, not those annotations."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Both files are tab-separated with a header row; the "
                    "engine's CSV reader decodes them."
                ),
                Claim(
                    "Each file's columns are named by its own header; the "
                    "relations read the columns the file names, not "
                    "positions."
                ),
            ),
        ),
    )
