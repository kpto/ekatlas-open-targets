"""The pinned DepMap CRISPR gene-effect matrix of the release mirror."""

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


class DepmapCrisprGeneEffects(Asset):

    options = AssetOptions(
        name="depmap_crispr_gene_effects",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the DepMap CRISPR gene-effect matrix pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every model-by-gene cell the pinned matrix file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the DepMap CRISPR effect matrix fetch pinned for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="depmap-crispr-gene-effect-matrix",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "gene-essentiality"
                / "depmap"
            ),
            format="depmap-effect-matrix",
            members={
                "depmap_crispr_gene_effects": "CRISPRGeneEffect.csv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the CRISPR gene-effect source relation: the "
                "per-model gene-effect values the pinned matrix states, one "
                "cell per model-gene pair, exactly as the file gives them.",
                limitations=(
                    Limitation(
                        "The file is a wide matrix: 1,361 model rows by "
                        "18,434 gene columns labelled in the file's "
                        "'SYMBOL (entrez)' form. The decoder reads it cell "
                        "by cell; the model metadata and the expression and "
                        "mutation files pinned beside it back no relation "
                        "here.",
                    ),
                    Limitation(
                        "An empty cell states no effect for that "
                        "model-gene pair: it is an absence, not a zero. "
                        "The pinned file states 814,645 such empty cells.",
                    ),
                    Limitation(
                        "The file states no gene identifier beyond its "
                        "column label; resolving those labels to the "
                        "platform's gene universe is a declared relation, "
                        "not part of this decode.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file states one row per model and one column per "
                    "gene; every model-gene pair carries exactly one cell, "
                    "and no two gene columns carry one label."
                ),
            ),
        ),
    )
