"""The pinned Reactome evidence file of the release mirror."""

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


class ReactomeEvidence(Asset):

    options = AssetOptions(
        name="reactome_evidence",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Reactome evidence file pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every curated reaction-disease evidence row the pinned "
                "file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the curated Reactome evidence export fetched for this "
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
                "reactome_evidence_rows": "reactome.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the Reactome evidence source relation: the curated "
                "reaction-disease evidence rows the pinned file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence mirror; "
                        "it does not state current curation content."
                    ),
                    Limitation(
                        "The file states no row identity and carries no "
                        "score column: its eleven columns state the "
                        "statement, its identifiers, its citations and its "
                        "pathway list, and nothing about the statement's "
                        "strength."
                    ),
                    Limitation(
                        "The file's rows arrive already harmonised: they "
                        "carry UniProt accessions, DOID source disease "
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
                    "'reactome' and the same datatype 'affected_pathway'."
                ),
            ),
        ),
    )
