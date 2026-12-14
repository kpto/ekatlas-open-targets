"""The pinned HPO annotation file (phenotype.hpoa)."""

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


class PhenotypeHpoa(Asset):

    options = AssetOptions(
        name="phenotype_hpoa",
        version="2026-09-02",
        profile=AssetProfile(
            subject=(
                "the HPO annotation file phenotype.hpoa pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every annotation row the file states: one disease "
                "identifier, one HPO term and the curators' qualifiers per "
                "row"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the file's own header dates the annotation set "
                "2026-09-02 and names HPO v2026-09-01"
            ),
        ),
        layout=AssetLayout(
            kind="hpoa-tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "disease"
            ),
            format="hpoa-tsv",
            members={
                "phenotype_hpoa_annotations": "phenotype.hpoa",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the disease_phenotype source relation: the disease- "
                "to-phenotype annotations HPO's curators state, exactly as "
                "the file states them.",
                limitations=(
                    Limitation(
                        "A pinned annotation set; it does not state "
                        "current HPO annotation content."
                    ),
                    Limitation(
                        "The file's leading '#' lines are its own header "
                        "(description, version, tracker, HPO version); the "
                        "decoder reads them as file-level metadata, not as "
                        "annotation rows."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is tab-separated with a header row; the "
                    "decoder reads the file's own header and fails on any "
                    "row whose field count differs from it."
                ),
                Claim(
                    "The disease identifiers the file states are OMIM, "
                    "ORPHA and DECIPHER accessions; the phenotype "
                    "identifiers are HPO terms in colon form."
                ),
            ),
        ),
    )