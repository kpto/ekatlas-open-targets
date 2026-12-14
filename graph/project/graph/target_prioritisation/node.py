"""The platform's prioritisation record: a reference entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class TargetPrioritisationNode(Node):

    options = NodeOptions(
        name="target_prioritisation",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a prioritisation reference entry: a weighted "
                "mouse-phenotype term or a subcellular-location vocabulary "
                "term the pinned prioritisation inputs state, the reference "
                "the platform's target-prioritisation features read.",
                limitations=(
                    Limitation(
                        "The record is a reference entry, not a per-target "
                        "attribute: the pinned input files state no target "
                        "key, and the published per-target prioritisation "
                        "table is built from other slices' outputs and "
                        "scoring policy this mirror does not re-derive. No "
                        "record here asserts a per-target feature.",
                    ),
                    Limitation(
                        "The two namespaces the record carries are disjoint: "
                        "mouse-phenotype term identifiers and UniProt "
                        "subcellular-location identifiers never collide, so "
                        "one key space holds both.",
                    ),
                    Limitation(
                        "The records carry the terms' identifiers only; the "
                        "labels, scores, categories and links the files "
                        "state are carried by the relations, not the "
                        "records.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A prioritisation record is one reference term — a "
                    "weighted phenotype term or a location vocabulary term "
                    "— identified by the term identifier the pinned file "
                    "states.",
                ),
            ),
        ),
    )
