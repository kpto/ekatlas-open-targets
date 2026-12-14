"""The platform's target record: a gene as drug-target candidate."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class TargetNode(Node):

    options = NodeOptions(
        name="target",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a gene as a drug-target candidate: the record a "
                "researcher starts from when the platform is asked which "
                "targets are implicated in which diseases.",
                limitations=(
                    Limitation(
                        "A target record's existence asserts candidacy in the "
                        "platform's namespace; it does not assert functional "
                        "importance, druggability, safety or therapeutic "
                        "benefit."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A target is one Ensembl gene, identified by its Ensembl "
                    "stable identifier.",
                ),
            ),
        ),
    )