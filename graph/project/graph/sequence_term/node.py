"""The platform's sequence-term record: a Sequence Ontology lookup entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class SequenceTermNode(Node):

    options = NodeOptions(
        name="sequence_term",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a Sequence Ontology term as the platform's "
                "sequence-feature reference entry: the vocabulary a "
                "researcher follows when evidence names a sequence feature "
                "class.",
                limitations=(
                    Limitation(
                        "A sequence-term record's existence asserts index "
                        "membership in the pinned export; it asserts "
                        "nothing about the term's current SO content, "
                        "hierarchy, definition or obsolescence."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A sequence term is one Sequence Ontology class, "
                    "identified by its SO CURIE.",
                ),
            ),
        ),
    )