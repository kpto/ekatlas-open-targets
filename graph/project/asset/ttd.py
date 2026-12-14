"""The pinned TTD full-data drug-disease mapping of the release mirror."""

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


class Ttd(Asset):

    options = AssetOptions(
        name="ttd",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the TTD full-data drug-disease mapping pinned for the "
                "Open Targets 26.12 release mirror: Therapeutic Targets "
                "Database full data download, version 10.1.01 (2024.03.30)"
            ),
            coverage=(
                "every drug-indication statement the pinned file makes"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the TTD full-data text export staged in the input mirror "
                "for this release"
            ),
        ),
        layout=AssetLayout(
            kind="ttd-text-export",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report" / "ttd.txt"
            ),
            format="ttd-text",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the TTD indication source relation the clinical "
                "family reads: every drug-indication statement the pinned "
                "file makes, exactly as the file makes them.",
                limitations=(
                    Limitation(
                        "The file states no row identity: an indication "
                        "row is a line inside a drug block, and the "
                        "release's own report identifiers are hashes of "
                        "row content this slice does not reproduce."
                    ),
                    Limitation(
                        "The file's column-label row names a 'Disease "
                        "entry' column the data rows do not fill: each "
                        "data row states three values — the indication "
                        "text, the ICD-11 entry and the clinical status — "
                        "and the decoder states exactly those three, "
                        "inventing no fourth."
                    ),
                    Limitation(
                        "The file carries a front-matter block — title "
                        "provenance and a column-label block restating the "
                        "record tags — delimited by two dash-only "
                        "separator lines; the decoder skips the front "
                        "matter and decodes the record blocks after it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one text file: 23,719 drug blocks, "
                    "each stating one drug identifier, one drug name and "
                    "one or more indication rows — 30,314 rows in all."
                ),
                Claim(
                    "Each indication row states its ICD-11 entry with the "
                    "file's own 'ICD-11: ' prefix, or '#N/A' where the "
                    "file states none."
                ),
            ),
        ),
    )
