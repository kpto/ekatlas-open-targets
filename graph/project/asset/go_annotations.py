"""The pinned Gene Ontology Annotation file of the release mirror."""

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


class GoAnnotations(Asset):

    options = AssetOptions(
        name="go_annotations",
        version="2026-11-04",
        profile=AssetProfile(
            subject=(
                "the UniProt Gene Ontology Annotation file pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene-to-term annotation the pinned file states for "
                "the human reference proteome"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the UniProt GOA human annotation file fetched for this "
                "release; the file's own generation line dates it "
                "2026-11-04 and its go-version line names the 2026-10-23 "
                "Gene Ontology release"
            ),
        ),
        layout=AssetLayout(
            kind="goa-gaf",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "go"
            ),
            format="goa-gaf",
            members={
                "goa_human_annotations": "goa_human.gaf.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the GO annotation source relation: every "
                "gene-to-term annotation the pinned file states for the "
                "human reference proteome, exactly as the file states "
                "them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the annotation file; it does "
                        "not state current GOA content, and the release it "
                        "was generated against is the file's own "
                        "go-version statement, not a current ontology "
                        "release."
                    ),
                    Limitation(
                        "The mirror stages two further annotation files "
                        "beside this one in the same directory — an "
                        "RNA-gene GAF and an evidence-file variant — and "
                        "this asset declares only the protein annotation "
                        "file; the other files back no relation here."
                    ),
                    Limitation(
                        "The file's header metadata — the format version, "
                        "generation date, go-version and the provenance "
                        "notes the header states — is not an annotation "
                        "row and backs no field of the relation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is gzipped GAF 2.2 text: comment lines open "
                    "with '!', then one annotation per line, "
                    "tab-separated, with no header row; the file states "
                    "828,740 annotation rows, measured, and every row "
                    "states the same 17 columns."
                ),
            ),
        ),
    )
