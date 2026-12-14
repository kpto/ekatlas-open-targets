"""The platform's clinical-target record."""

from ekatlas import (
    Array,
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class ClinicalTargetNode(Node):

    options = NodeOptions(
        name="clinical_target",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one target-drug pair as the platform's "
                "clinical-target record: the record a researcher reaches "
                "when asking which target a drug's mechanism candidates "
                "act on and which clinical-report diseases and studies the "
                "pair's drug carries.",
                limitations=(
                    Limitation(
                        "A record asserts only that the pinned mechanism "
                        "candidates state the drug-target link and the "
                        "pinned clinical-report mapping links the drug to "
                        "the studies and diseases stated; it asserts no "
                        "causal, mechanistic or clinical claim, and no "
                        "maximum clinical stage — the release's stage "
                        "ranking and quality-control exclusions are policy "
                        "the staged assets do not state."
                    ),
                    Limitation(
                        "The release's target-drug pairs attribute targets "
                        "through its published mechanism dataset; the pairs "
                        "here come from the pre-gate candidate extraction, "
                        "so absence of a record is not absence of a "
                        "target-drug relationship."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A clinical-target record is one drug-target pair the "
                    "platform's mechanism and clinical-report relations "
                    "jointly state, with the diseases and studies the "
                    "pinned mapping states for the pair's drug."
                ),
            ),
        ),
    )

    diseases: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The deduplicated disease accessions the pinned "
                    "clinical-report mapping states for the pair's drug.",
                ),
            ),
        ),
    )

    studies: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The deduplicated study identifiers the pinned "
                    "clinical-report mapping states for the pair's drug.",
                ),
            ),
        ),
    )
