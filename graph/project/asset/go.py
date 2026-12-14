"""The pinned Gene Ontology OBO file of the release mirror."""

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


class Go(Asset):

    options = AssetOptions(
        name="go",
        version="2026-07-26",
        profile=AssetProfile(
            subject=(
                "the Gene Ontology OBO file pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every stanza the pinned file states — terms and property "
                "definitions of the Gene Ontology"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the classic OBO text file whose own data-version line "
                "dates it releases/2026-07-26"
            ),
        ),
        layout=AssetLayout(
            kind="obo-text",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "go"
            ),
            format="go-obo-text",
            members={
                "go_stanza": "go.obo",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the GO stanza source relation: every stanza the "
                "pinned Gene Ontology file states, exactly as the file "
                "declares them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the Gene Ontology release; "
                        "its version statement is the file's own "
                        "data-version, and it does not state current GO "
                        "content."
                    ),
                    Limitation(
                        "The file's header metadata — format version, "
                        "subset definitions, identifier spaces and the "
                        "ontology's root properties — is not a stanza and "
                        "backs no field of the relation the slice reads.",
                    ),
                    Limitation(
                        "The release's annotation inputs — the Gene "
                        "Ontology Annotation files the mirror fetched "
                        "beside this one — state gene-to-term annotations; "
                        "they back no relation this slice reads.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is classic OBO text: header lines, then "
                    "[Term] and [Typedef] stanzas, each line one "
                    "'tag: value'; the release's 48,340 term stanzas and "
                    "11 property-definition stanzas, measured, are all it "
                    "states."
                ),
            ),
        ),
    )