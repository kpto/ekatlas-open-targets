"""The cross-reference members of the pinned Ensembl human core dump."""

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


class EnsemblHumanCoreXrefs(Asset):

    options = AssetOptions(
        name="ensembl_human_core_xrefs",
        version="116",
        profile=AssetProfile(
            subject=(
                "the cross-reference tables of the Ensembl 116 human core "
                "database (GRCh38) the release mirror pins"
            ),
            coverage=(
                "every external-database, xref and object-xref row of the "
                "pinned snapshot; this slice's relations declare the "
                "columns the resolution reads"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="the Ensembl MySQL core dump pinned for this release",
        ),
        layout=AssetLayout(
            kind="ensembl-mysql-core-dump",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "ensembl" / "homo_sapiens"
            ),
            format="ensembl-tsv",
            members={
                "ensembl_external_db": "external_db.txt.gz",
                "ensembl_xref": "xref.txt.gz",
                "ensembl_object_xref": "object_xref.txt.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the accession-resolution source relations: the "
                "pinned snapshot's external-database, xref and object-xref "
                "rows, exactly as the snapshot states them, so a ChEMBL "
                "slice can resolve the UniProt accessions its components "
                "state to genes of the platform's universe.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of Ensembl 116; it does not "
                        "state current Ensembl content."
                    ),
                    Limitation(
                        "Its internal integer identifiers are the dump's "
                        "own; they are not platform identities, and only "
                        "the stable identifier names a gene across sources."
                    ),
                    Limitation(
                        "Only the members the layout names are in scope; "
                        "the dump's other tables back no relation here, and "
                        "the gene-universe slice's asset separately "
                        "declares the gene, sequence-region and transcript "
                        "members."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The dump's tab-separated members are headerless; their "
                    "columns follow the dump's table order and its null is "
                    "the two-character sequence backslash-N."
                ),
            ),
        ),
    )
