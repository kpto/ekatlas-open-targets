"""The platform's ClinGen evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ClingenEvidenceNode(Node):

    options = NodeOptions(
        name="clingen_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one ClinGen gene-disease validity statement as the "
                "platform's evidence record: the record a researcher reaches "
                "when asking what the ClinGen curation states about a gene "
                "and a disease.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "download states this curation entry; it asserts no "
                        "causal, mechanistic or clinical claim, and the "
                        "stated classification includes Refuted, Disputed and "
                        "No Known Disease Relationship entries, so a record "
                        "does not assert that the gene-disease relationship "
                        "is supported."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "gene symbol, MONDO identifier, expert panel and mode "
                        "of inheritance, not by a platform accession; it "
                        "carries no resolved target or disease identity, no "
                        "score and no direction of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A ClinGen evidence record is one curation entry the "
                    "pinned download states for a gene and a disease, with "
                    "the classification, expert panel, mode of inheritance "
                    "and date the file gives it."
                ),
            ),
        ),
    )
