"""The pinned Ensembl human core database dump backing the gene universe."""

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


class EnsemblHumanCore(Asset):

    options = AssetOptions(
        name="ensembl_human_core",
        version="116",
        profile=AssetProfile(
            subject="the Ensembl 116 human core database (GRCh38)",
            coverage=(
                "every gene and sequence region of the human core database as "
                "the fetched snapshot states them"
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
                "ensembl_gene": "gene.txt.gz",
                "ensembl_seq_region": "seq_region.txt.gz",
                "ensembl_transcript": "transcript.txt.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the gene-universe source relations the platform's target "
                "namespace is scoped from, exactly as the pinned Ensembl "
                "snapshot states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of Ensembl 116; it does not state "
                        "current Ensembl content."
                    ),
                    Limitation(
                        "Its internal integer identifiers are the dump's own; "
                        "they are not platform identities."
                    ),
                    Limitation(
                        "Only the members the layout names are in scope; the "
                        "dump's other tables back no relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The dump's tab-separated members are headerless; their "
                    "columns follow the dump's table order and its null is the "
                    "two-character sequence backslash-N."
                ),
            ),
        ),
    )