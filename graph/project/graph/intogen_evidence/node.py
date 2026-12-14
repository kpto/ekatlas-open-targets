"""The platform's IntOGen evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class IntogenEvidenceNode(Node):

    options = NodeOptions(
        name="intogen_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one IntOGen compendium driver-gene statement as the "
                "platform's evidence record: the record a researcher "
                "reaches when asking what the compendium states about a "
                "gene in a cohort and cancer type.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "compendium states this driver-gene entry; it "
                        "asserts no causal, mechanistic or clinical claim, "
                        "and no direction of effect the compendium does "
                        "not state."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "gene symbol, cohort and cancer type, not by a "
                        "platform accession; it carries no resolved target "
                        "or disease identity and no rescaled score."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An IntOGen evidence record is one gene the compendium "
                    "states as a driver in one cohort, with the q-value, "
                    "role and sample counts the compendium gives it."
                ),
            ),
        ),
    )
