"""The edge from a target to the disease it is implicated in."""

from ekatlas import (
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    PropertySlot,
    Purpose,
    property,
)

from project.graph.disease.node import DiseaseNode
from project.graph.target.node import TargetNode


class AssociatedWithEdge(Edge[TargetNode, DiseaseNode]):
    association_score: PropertySlot[float] = property(
        meaning=Meaning(
            purpose=Purpose(
                "Carry the pair's integrated score as the value a "
                "researcher reads when the platform is asked how strongly "
                "the evidence implicates the target in the disease.",
                limitations=(
                    Limitation(
                        "The score is a ranking signal within a release, "
                        "not a confidence measure, a probability or an "
                        "approval; it does not replace any evidence "
                        "source's own caveats."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The score covers the evidence streams the release's "
                    "scored evidence declares; it is not the release's "
                    "published score for the pair.",
                ),
            ),
        ),
    )

    options = EdgeOptions(
        name="target_associated_with_disease",
        annotations=(EdgeLabel("ASSOCIATED_WITH"),),
        meaning=Meaning(
            purpose=Purpose(
                "Carry the association as the platform's core claim: one "
                "target is implicated in one disease at the integrated "
                "score the declared evidence supports, for a researcher "
                "identifying and prioritising therapeutic drug targets.",
                limitations=(
                    Limitation(
                        "The edge is hypothesis-level prioritisation, not "
                        "a causal, mechanistic or clinical claim; an "
                        "association is not a finding that the target "
                        "treats or causes the disease."
                    ),
                    Limitation(
                        "Absence of an association is not evidence of "
                        "absence; the scored evidence declares only the "
                        "two streams it names."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Every association names exactly one target and one "
                    "disease, and links back to the evidence rows it was "
                    "built from."
                ),
            ),
        ),
    )
