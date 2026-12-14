"""The pinned ClinGen gene-disease validity download of the release mirror."""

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


class Clingen(Asset):

    options = AssetOptions(
        name="clingen",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the ClinGen gene-disease validity download pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every curation entry the pinned download states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the ClinGen gene-disease validity download fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence"
            ),
            format="csv-preamble",
            members={
                "clingen_rows": "clingen.csv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the ClinGen curation source relation: the gene-disease "
                "validity entries the pinned download states, exactly as the "
                "file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the ClinGen download; it does "
                        "not state current ClinGen content."
                    ),
                    Limitation(
                        "The download carries a metadata preamble the decoder "
                        "does not turn into curation rows: a title line "
                        "('CLINGEN GENE DISEASE VALIDITY CURATIONS'), a "
                        "creation line ('FILE CREATED: 2026-11-17') and a "
                        "source-webpage line; those rows state what the file "
                        "is, when it was created and where it came from, not "
                        "a curation, and the relation reads the curation rows "
                        "only."
                    ),
                    Limitation(
                        "The download separates its header and data with rows "
                        "of '+' filler; those rows are the file's own layout, "
                        "not curation entries, and the decoder skips them."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is a quoted comma-separated download whose "
                    "column header row states ten column names — GENE SYMBOL, "
                    "GENE ID (HGNC), DISEASE LABEL, DISEASE ID (MONDO), MOI, "
                    "SOP, CLASSIFICATION, ONLINE REPORT, CLASSIFICATION DATE "
                    "and GCEP — and whose data rows follow that header."
                ),
                Claim(
                    "The relation reads the file's own header names by "
                    "position, not a fixed column list; a header the file "
                    "states differently is a mismatch the decoder fails on."
                ),
            ),
        ),
    )
