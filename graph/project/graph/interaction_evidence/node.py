"""The platform's interaction-evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class InteractionEvidenceNode(Node):

    options = NodeOptions(
        name="interaction_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one evidence statement supporting an interaction "
                "as the platform's evidence record: for a researcher "
                "asking why a pair of molecules is stated to interact, "
                "the evidence the pinned sources give — the export's "
                "MI-annotated evidence entries with their detection "
                "methods, publications and identifiers, and the STRING "
                "files' positive evidence channels with their scores.",
                limitations=(
                    Limitation(
                        "One record kind carries two evidence models — "
                        "curated MI-annotated experiments and "
                        "statistical channels — distinguished by the "
                        "source value; the export's fields are absent on "
                        "channel rows and the channels' absent fields on "
                        "entry rows.",
                    ),
                    Limitation(
                        "The sources state no evidence-entry identity: "
                        "the record is keyed by a declared composition, "
                        "identically-stated entries share one declared "
                        "key, and entries without both interactor "
                        "identities supply no record; the release "
                        "likewise publishes its evidence rows without a "
                        "primary key.",
                    ),
                    Limitation(
                        "An evidence record names the pair it supports "
                        "by source and the two interactor identities; "
                        "where the export states several role-distinct "
                        "statements for one pair, the evidence links to "
                        "each of them, and no record here resolves an "
                        "interactor to a platform identity.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An evidence record is one evidence statement a "
                    "pinned source makes in support of an interaction "
                    "between two molecules."
                ),
            ),
        ),
    )