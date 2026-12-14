"""The platform's Reactome pathway record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ReactomePathwayNode(Node):

    options = NodeOptions(
        name="reactome_pathway",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one Reactome pathway statement as the platform's "
                "record of the pathway vocabulary: the record a researcher "
                "reaches when asking what the pinned Reactome file states "
                "about a pathway and which parent pathways it states for it.",
                limitations=(
                    Limitation(
                        "A record is a pathway statement, not disease-target "
                        "evidence: its existence asserts only that the pinned "
                        "file states this pathway, and it asserts no causal, "
                        "mechanistic or clinical claim and nothing about the "
                        "pathway's involvement in any disease."
                    ),
                    Limitation(
                        "The record carries no computed hierarchy: the "
                        "parent-child relations the file states are carried as "
                        "edges, and the release's computed ancestors, "
                        "descendants and root-to-pathway paths are not derived "
                        "here. The record covers the human pathways the "
                        "release scopes to, while the file itself states every "
                        "species."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A Reactome pathway record is one human pathway the pinned "
                    "file states, with the name the file gives it."
                ),
            ),
        ),
    )
