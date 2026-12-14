"""The platform's clinical-indication record."""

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


class ClinicalIndicationNode(Node):

    options = NodeOptions(
        name="clinical_indication",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one drug-disease pair as the platform's "
                "clinical-indication record: the record a researcher "
                "reaches when asking which diseases a drug's clinical "
                "reports indicate and which studies support each pair.",
                limitations=(
                    Limitation(
                        "A record asserts only that the pinned mapping "
                        "states a study link for the pair; it asserts no "
                        "approval, no maximum clinical stage and no "
                        "causality — the release's stage ranking and "
                        "quality-control exclusions are policy the staged "
                        "assets do not state."
                    ),
                    Limitation(
                        "The release's indication pairs span all "
                        "providers' reports; the pairs here come only "
                        "from the studies the pinned mapping resolves, so "
                        "absence of a record is not absence of "
                        "indication."
                    ),
                    Limitation(
                        "The drug and disease identities are the "
                        "accessions the mapping states; no further "
                        "resolution is performed here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A clinical-indication record is one drug-disease "
                    "pair the pinned mapping's links support, with the "
                    "studies whose links support it."
                ),
            ),
        ),
    )

    studies: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The deduplicated study identifiers whose "
                    "clinical-report links support the pair, as the "
                    "pinned mapping states them.",
                ),
            ),
        ),
    )
