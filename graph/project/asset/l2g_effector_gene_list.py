"""The pinned presumed-effector gene list of the release mirror."""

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


class L2gEffectorGeneList(Asset):

    options = AssetOptions(
        name="l2g_effector_gene_list",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the presumed-effector gene list pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every disease-target pair the pinned list states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's effector-gene-list intermediate, "
                "fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate" / "l2g_effector_gene_list"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the effector-gene-list source relation: every "
                "disease-target pair the pinned list states, exactly as "
                "the list states it.",
                limitations=(
                    Limitation(
                        "The list states the release's label policy, not a "
                        "curation: its pairs are presumed effectors "
                        "assembled from rare-variant evidence, clinical "
                        "precedence and an OTG gold standard this mirror "
                        "does not hold — the gold-standard input is "
                        "absent, so the list cannot be re-derived from "
                        "the mirror.",
                    ),
                    Limitation(
                        "The list names diseases in several ontologies and "
                        "genes by Ensembl identifier; it states no locus, "
                        "credible set, variant or score.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states Parquet part files; the engine's "
                    "Parquet reader reads the directory as one table."
                ),
                Claim(
                    "One row per disease-target pair; the list states no "
                    "two rows with one pair."
                ),
            ),
        ),
    )