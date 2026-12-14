"""The pinned Ensembl Compara homology tables behind the homology index."""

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


class ComparaHomologies(Asset):

    options = AssetOptions(
        name="compara_homologies",
        version="116",
        profile=AssetProfile(
            subject=(
                "the Ensembl Compara homology tables pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every homology pair the protein and non-coding RNA "
                "tables state for the thirteen species the mirror fetched"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the Compara tables fetched for this release; the mirror's "
                "species dictionary dates the core databases at release "
                "116"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "homologue"
            ),
            format="csv",
            members={
                "compara_homology_rows": "homologies/*.tsv.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the homology source relation: every homology pair "
                "the pinned Compara tables state for the thirteen species "
                "the mirror fetched, exactly as the tables state them.",
                limitations=(
                    Limitation(
                        "The mirror fetched the protein and non-coding RNA "
                        "tables of thirteen species only; Compara's other "
                        "species are absent, and a pair whose species "
                        "outside the mirror were involved is not stated "
                        "here."
                    ),
                    Limitation(
                        "The tables state the pairs they compute; which "
                        "species a pair's homologue side may take is the "
                        "tables' own choice, and the files state no "
                        "whitelist."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each table is a gzipped, tab-separated file with a "
                    "header row; the engine's CSV reader decodes them and "
                    "the member's pattern unions the species' tables."
                ),
                Claim(
                    "The tables state gene identifiers, species, identity "
                    "percentages, the homology type and the high-confidence "
                    "flag; the high-confidence flag is stated as '1', '0' "
                    "or the string 'NULL', and an identity cell the table "
                    "leaves empty is absent."
                ),
            ),
        ),
    )