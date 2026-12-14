"""The platform's candidate enhancer-gene link record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class EnhancerToGeneNode(Node):

    options = NodeOptions(
        name="enhancer_to_gene",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a candidate enhancer-gene regulatory link as the "
                "platform's record of the rE2G release's epigenetics-"
                "based links: the record a researcher reaches when "
                "evidence implicates a genomic interval against a gene "
                "and the underlying regulatory claim must be named.",
                limitations=(
                    Limitation(
                        "A record's existence asserts that the pinned "
                        "release states the link within its own score "
                        "bounds; a candidate link is a model-generated "
                        "hypothesis, not an established regulatory "
                        "interaction, and the record asserts no causal, "
                        "mechanistic or clinical claim.",
                    ),
                    Limitation(
                        "The record carries no biosample resolution, no "
                        "quality-control flag, no transitive or "
                        "distance-derived attribute and no study "
                        "narrative: the release computes those and this "
                        "slice restates none of them.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An enhancer-gene record is one candidate link the "
                    "pinned rE2G files state, identified by the file "
                    "accession, the interval and the gene the files "
                    "state for it.",
                ),
            ),
        ),
    )