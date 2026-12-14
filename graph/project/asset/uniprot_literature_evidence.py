"""The pinned UniProt literature evidence file of the release mirror."""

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


class UniProtLiteratureEvidence(Asset):

    options = AssetOptions(
        name="uniprot_literature_evidence",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the UniProt literature evidence file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every protein-disease literature evidence row the pinned "
                "file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the newline-delimited JSON evidence file fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="ndjson-gzip",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence"
            ),
            format="json",
            members={
                "uniprot_literature_evidence_rows": (
                    "uniprot_literature.json.gz"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the UniProt literature evidence source relation: the "
                "literature evidence rows the pinned file states, exactly "
                "as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence "
                        "mirror; it does not state current UniProt "
                        "content."
                    ),
                    Limitation(
                        "The file states no row identity and carries no "
                        "score column: its rows state the protein, the "
                        "disease statement, the confidence category and "
                        "the cited publications, and nothing about the "
                        "statement's strength."
                    ),
                    Limitation(
                        "The file's rows arrive already harmonised: they "
                        "carry UniProt accessions, OMIM source disease "
                        "identifiers and mapped disease identifiers an "
                        "upstream curation export resolved; the pinned "
                        "inputs do not document that resolution."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is newline-delimited JSON, gzipped: one JSON "
                    "object per line; the engine's JSON reader decodes it."
                ),
                Claim(
                    "Every stated row carries the same datasource label "
                    "'uniprot_literature', the same datatype "
                    "'genetic_literature' and the same target modulation "
                    "'up_or_down'."
                ),
            ),
        ),
    )
