"""The platform's CRISPR screen evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class CrisprScreenEvidenceNode(Node):

    options = NodeOptions(
        name="crispr_screen_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned CRISPRbrain hit call as the platform's "
                "record of CRISPR screen evidence: the record a researcher "
                "reaches when asking what a CRISPRbrain screen file states "
                "about a gene.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this hit call with its stated class and "
                        "statistics; it asserts no causal, mechanistic or "
                        "clinical claim, and no disease association — the "
                        "record carries no disease identity."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "study name, gene, TSS identifier and phenotype "
                        "score, not by a platform accession; it carries the "
                        "file's own statistics — no rescaled score, no "
                        "literature, no direction and no study annotation of "
                        "its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A CRISPR screen evidence record is one gene-level hit "
                    "call a pinned CRISPRbrain hit-list file states, with "
                    "the statistics and hit class the file gives it."
                ),
            ),
        ),
    )