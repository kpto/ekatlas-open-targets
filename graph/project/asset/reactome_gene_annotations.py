"""The pinned Reactome gene-pathway annotation file of the release mirror."""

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


class ReactomeGeneAnnotations(Asset):

    options = AssetOptions(
        name="reactome_gene_annotations",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Reactome gene-to-pathway annotation file pinned for "
                "the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene-pathway annotation the pinned file states, "
                "across all species it covers"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the Ensembl-to-Reactome annotation export fetched for "
                "this release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "reactome"
            ),
            format="headerless-tsv",
            members={
                "reactome_gene_annotations": "Ensembl2Reactome.txt",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the Reactome gene-annotation source relation: every "
                "gene-pathway annotation the pinned file states, exactly "
                "as the file states them, across every species it names.",
                limitations=(
                    Limitation(
                        "The file states no release version or date; the "
                        "snapshot's vintage is not carried by the data."
                    ),
                    Limitation(
                        "The file states no human-only scope: it annotates "
                        "genes of every species it covers, and scoping to "
                        "human annotations is a decision a derived "
                        "relation declares, not the file's own claim."
                    ),
                    Limitation(
                        "The first column mixes identifier schemes: some "
                        "rows name a gene by an Ensembl gene identifier "
                        "and others by another Ensembl identifier scheme; "
                        "the file states no scheme marker."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is tab-separated with no header row: one row "
                    "per gene-pathway annotation as the gene identifier, "
                    "the pathway identifier, the pathway URL, the pathway "
                    "name, the evidence code and the species, in that "
                    "order."
                ),
                Claim(
                    "The columns are positional: the decoder assigns the "
                    "declared names by column order, so a file whose "
                    "columns are reordered would silently misread unless "
                    "the declaration is reordered with it."
                ),
            ),
        ),
    )
