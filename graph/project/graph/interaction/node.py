"""The platform's interaction record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class InteractionNode(Node):

    options = NodeOptions(
        name="interaction",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one stated molecular interaction as the "
                "platform's interaction record: for a researcher "
                "exploring the platform, the assertion that a pinned "
                "source states an interaction between two molecules — "
                "which source states it, which molecules it names by the "
                "source's own identifiers, what roles and taxa the "
                "source states for them, and what score the source gives "
                "the statement.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that a pinned "
                        "source states this interaction; it asserts no "
                        "physical, functional or causal claim beyond "
                        "what the source states, and no mechanism.",
                    ),
                    Limitation(
                        "The record is keyed by the declared composition "
                        "of source, both interactor identities and both "
                        "stated biological roles, not by a platform "
                        "accession; it carries the interactors as the "
                        "sources name them and performs no identity "
                        "resolution, and a record here is not a resolved "
                        "target identity.",
                    ),
                    Limitation(
                        "One row means the interaction as its source "
                        "states the pair: the export states both orders "
                        "where its statements differ by role, the STRING "
                        "file states each pair in both orders, and no "
                        "reverse row is added and no unordered "
                        "deduplication performed here; symmetry or "
                        "direction beyond what a source states is not "
                        "asserted.",
                    ),
                    Limitation(
                        "The reactome and signor labels are source "
                        "values inside the one IntAct export, not "
                        "separate sources, and their statements carry no "
                        "score; the scores this record carries are the "
                        "sources' own, on their own scales, and are not "
                        "confidence measures.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An interaction record is one interaction statement a "
                    "pinned source makes about two molecules, as that "
                    "source states it."
                ),
            ),
        ),
    )