"""The platform's ProjectScore CRISPR evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ProjectScoreEvidenceNode(Node):

    options = NodeOptions(
        name="project_score_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned ProjectScore disease association as the "
                "platform's record of CRISPR-screen evidence: the record a "
                "researcher reaches when asking what the ProjectScore "
                "analysis states about a gene-disease association.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this association from its prioritised-"
                        "hit selection, whose criterion the release does not "
                        "restate; it asserts no causal, mechanistic or "
                        "clinical claim."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "gene symbol and EFO disease identifier, not by a "
                        "platform accession; it carries the file's own "
                        "priority score — no rescaled score — and no "
                        "literature, direction or per-hit provenance of its "
                        "own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A ProjectScore evidence record is one gene-disease "
                    "association the pinned file states for a cancer type, "
                    "with the priority score the file gives it."
                ),
            ),
        ),
    )