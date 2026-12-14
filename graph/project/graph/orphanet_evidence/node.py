"""The platform's Orphanet evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class OrphanetEvidenceNode(Node):

    options = NodeOptions(
        name="orphanet_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one Orphanet disorder-gene association as the "
                "platform's evidence record: the record a researcher reaches "
                "when asking what Orphanet states about a gene and a rare "
                "disease.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "document states this association; it asserts no "
                        "causal, mechanistic or clinical claim, and the stated "
                        "association types include those the release excludes "
                        "and the statuses include 'Not yet assessed', so a "
                        "record does not assert that the association is "
                        "supported or assessed."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "OrphaCode, gene symbol, association type name and "
                        "status name, not by a platform accession; the gene's "
                        "Ensembl cross-reference is one of its stated external "
                        "references rather than a selected identity, and the "
                        "record carries no resolved target identity, no score "
                        "and no allele origin of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An Orphanet evidence record is one disorder-gene "
                    "association the pinned document states, with the "
                    "association type, status and validation source the "
                    "document gives it."
                ),
            ),
        ),
    )
