"""The pinned HGNC complete-set gene catalogue of the release mirror."""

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


class HgncCompleteSet(Asset):

    options = AssetOptions(
        name="hgnc_complete_set",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the HGNC complete-set gene catalogue pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene record the pinned catalogue states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the HGNC catalogue fetch pinned for this release"
            ),
        ),
        layout=AssetLayout(
            kind="hgnc-gene-catalogue",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "genenames"
            ),
            format="json-doc-array",
            members={
                "hgnc_gene": "hgnc_complete_set.json#response.docs",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the gene-catalogue source relation the platform's "
                "symbol resolution reads: the gene records the pinned "
                "catalogue states, exactly as it states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the catalogue; it does not "
                        "state current HGNC content."
                    ),
                    Limitation(
                        "The document is a query response carrying one "
                        "array of gene records; the decoder reads that "
                        "array and nothing else the document may carry. "
                        "The record fields beyond the symbol and the "
                        "Ensembl gene identifier back no relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The document states one gene record per entry of its "
                    "response array; the decoder unnests that array."
                ),
                Claim(
                    "Each record names the gene by its HGNC symbol and, "
                    "where the catalogue knows one, by its Ensembl gene "
                    "identifier."
                ),
            ),
        ),
    )
