"""The platform's Gene Ontology term record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class GoTermNode(Node):

    options = NodeOptions(
        name="go_term",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a Gene Ontology term as the platform's "
                "function-and-process vocabulary entry: the vocabulary a "
                "researcher follows when evidence names a gene's "
                "involvement in a biological process, molecular function "
                "or cellular component.",
                limitations=(
                    Limitation(
                        "A term record's existence asserts membership in "
                        "the pinned file's term index — obsolete terms "
                        "included, with the file's own obsolescence flag "
                        "on the relation, not on the record; it asserts "
                        "nothing about the term's current GO content, "
                        "hierarchy, definition or annotations.",
                    ),
                    Limitation(
                        "The record carries no hierarchy and no closure: "
                        "the file's is_a, part_of and relationship lines "
                        "and the release's computed ancestors and "
                        "descendants are not on the record, and a "
                        "consumer following a term's meaning must read "
                        "the source relations.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A Gene Ontology term record is one term the pinned "
                    "file states, identified by its GO identifier.",
                ),
            ),
        ),
    )