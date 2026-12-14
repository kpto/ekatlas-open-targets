"""The pinned Orphanet disorder-gene association document of the mirror."""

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


class Orphanet(Asset):

    options = AssetOptions(
        name="orphanet",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Orphanet en_product disorder-gene association document "
                "pinned for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every disorder-gene association the pinned document states "
                "across its disorders"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the Orphanet en_product XML document fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence"
            ),
            format="orphanet-xml",
            members={
                "orphanet_gene_associations": "orphanet.xml",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the Orphanet association source relation: the "
                "disorder-gene associations the pinned document states, "
                "exactly as the document states them, with the gene's "
                "stated synonyms and external references kept nested.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the Orphanet export; it does "
                        "not state current Orphanet content. The document "
                        "states its own vintage — JDBOR version '1.3.42 / "
                        "4.1.8 [2025-03-03]', dated 2026-06-23, copyright "
                        "Orphanet (c) 2026, licensed CC-BY-4.0."
                    ),
                    Limitation(
                        "The slice reads each disorder's identity (its "
                        "internal identifier, OrphaCode and name) and each "
                        "association's gene, type, status and validation; it "
                        "does not read the disorder's type or group "
                        "classification, the gene's type or locus, or the "
                        "disorder's expert link, so those document parts back "
                        "no relation here."
                    ),
                    Limitation(
                        "The document's internal JDBOR identifiers are the "
                        "document's own database keys, stable within this "
                        "pinned snapshot but not asserted as platform "
                        "identities."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The document states a DisorderList of disorders, each "
                    "nesting its DisorderGeneAssociationList; every "
                    "association states exactly one gene with its name, "
                    "symbol, synonym list and external-reference list, and "
                    "an association type, status and validation source."
                ),
                Claim(
                    "The document states a count attribute on each list it "
                    "fills; the decoder checks every stated count against the "
                    "elements it finds and fails on a mismatch."
                ),
            ),
        ),
    )
