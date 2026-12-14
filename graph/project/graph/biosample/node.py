"""The platform's biosample record: a tissue, cell type or cell line entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class BiosampleNode(Node):

    options = NodeOptions(
        name="biosample",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a tissue, cell type or cell line as the platform's "
                "biosample index entry: the record a researcher follows "
                "when evidence or a study names a biosample.",
                limitations=(
                    Limitation(
                        "A biosample record's existence asserts index "
                        "membership in the merged graphs; it asserts "
                        "nothing about the term's current ontology content, "
                        "its currency, or that the term is a biosample at "
                        "all — the merged graphs import terms the index "
                        "keeps without scoping.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A biosample is one term of the merged Cell Ontology, "
                    "Uberon and biosample EFO graphs, identified by the "
                    "identifier the merge states for it.",
                ),
            ),
        ),
    )