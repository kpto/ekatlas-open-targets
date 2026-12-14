"""The pinned DepMap common-essentials list of the release mirror."""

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


class DepmapCommonEssentials(Asset):

    options = AssetOptions(
        name="depmap_common_essentials",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the DepMap common-essentials gene list pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene label the pinned common-essentials file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the DepMap common-essentials list fetch pinned for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="depmap-common-essentials",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "gene-essentiality"
                / "depmap"
            ),
            format="csv",
            members={
                "depmap_common_essentials": (
                    "CRISPRInferredCommonEssentials.csv"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the common-essentials source relation: the gene "
                "labels the pinned curated list states as common "
                "essentials, exactly as the file gives them.",
                limitations=(
                    Limitation(
                        "The list is the file's own curated set: no "
                        "derivation from effect values is stated in the "
                        "file, and none is performed here.",
                    ),
                    Limitation(
                        "The file states gene labels in the effect matrix's "
                        "'SYMBOL (entrez)' form; it states no gene "
                        "identifier and no essentiality scores.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file states one label per row; no two rows carry "
                    "one label."
                ),
            ),
        ),
    )
