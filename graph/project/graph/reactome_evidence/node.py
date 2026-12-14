"""The platform's Reactome evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ReactomeEvidenceNode(Node):

    options = NodeOptions(
        name="reactome_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned Reactome curation statement as the "
                "platform's record of curated reaction-disease evidence: "
                "the record a researcher reaches when asking what the "
                "curation states about a protein, a disease and a "
                "reaction.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this curated statement; it asserts no "
                        "causal, mechanistic or clinical claim, and no "
                        "direction of effect the file does not state."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "protein accession, mapped disease identifier, "
                        "source disease identifier, reaction identifier "
                        "and target modulation, not by a platform "
                        "accession; it carries no resolved target or "
                        "disease identity, no score and no direction of "
                        "its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A Reactome evidence record is one curated statement "
                    "the pinned file states for a protein, a disease and a "
                    "reaction, with the target modulation, citations, "
                    "pathway list and variant descriptions the file gives "
                    "it."
                ),
            ),
        ),
    )
