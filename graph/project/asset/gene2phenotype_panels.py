"""The pinned Gene2Phenotype panel files of the release mirror."""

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


class Gene2PhenotypePanels(Asset):

    options = AssetOptions(
        name="gene2phenotype_panels",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Gene2Phenotype panel files pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every curation entry each of the seven panel files states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the Gene2Phenotype panel downloads fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "gene2phenotype"
            ),
            format="csv",
            members={
                "gene2phenotype_cancer_panel": "cancer.csv",
                "gene2phenotype_cardiac_panel": "cardiac.csv",
                "gene2phenotype_dd_panel": "dd.csv",
                "gene2phenotype_ear_panel": "ear.csv",
                "gene2phenotype_eye_panel": "eye.csv",
                "gene2phenotype_skeletal_panel": "skeletal.csv",
                "gene2phenotype_skin_panel": "skin.csv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the seven Gene2Phenotype panel source relations: the "
                "curation entries each pinned panel file states, exactly as "
                "the files state them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the panel downloads; it does "
                        "not state current Gene2Phenotype content."
                    ),
                    Limitation(
                        "Each file carries columns beyond the twelve the "
                        "relations declare — previous gene symbols, variant "
                        "types, the mechanism's support, categorisation and "
                        "evidence, phenotypes, mined publications, comments "
                        "and the review dates; those columns back no "
                        "relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The seven files are comma-separated with a header row, "
                    "and all seven state the same twenty-four column names; "
                    "the engine's CSV reader decodes each file by its own "
                    "header names, not by column position."
                ),
                Claim(
                    "An entry curated for more than one panel is repeated "
                    "in each of those files; the repetitions state the same "
                    "entry, and the panel column itself names every panel "
                    "the entry belongs to."
                ),
            ),
        ),
    )
