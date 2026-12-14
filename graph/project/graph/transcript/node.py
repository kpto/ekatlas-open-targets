"""The platform's transcript record: an Ensembl transcript index entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class TranscriptNode(Node):

    options = NodeOptions(
        name="transcript",
        meaning=Meaning(
            purpose=Purpose(
                "Carry an Ensembl transcript as the platform's transcript "
                "index entry: the record a researcher follows from a target "
                "to the transcripts its evidence is read against.",
                limitations=(
                    Limitation(
                        "A transcript record's existence asserts index "
                        "membership in the pinned snapshot; it asserts "
                        "nothing about the transcript's function, canonical "
                        "status, or clinical relevance."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A transcript is one Ensembl transcript, identified by its "
                    "ENST stable identifier.",
                ),
            ),
        ),
    )