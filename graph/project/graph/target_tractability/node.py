"""The platform's target-tractability record: a gene's bucket assessment."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class TargetTractabilityNode(Node):

    options = NodeOptions(
        name="target_tractability",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a gene's tractability bucket assessment: the record "
                "a researcher reaches when asking which tractability "
                "buckets a target belongs to across drug modalities.",
                limitations=(
                    Limitation(
                        "The record is one bucket assessment: it carries the "
                        "pinned file's membership statement for one "
                        "gene-modality-category, and no bucket definition, "
                        "druggability score or prediction.",
                    ),
                    Limitation(
                        "The bucket meanings live in the file's column "
                        "headers; the record asserts the file's membership "
                        "statement, not the judgements the buckets "
                        "aggregate.",
                    ),
                    Limitation(
                        "The 11 genes the file states off the canonical "
                        "chromosomes carry no record: the platform's gene "
                        "universe scopes them out.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A tractability record is one gene's membership in one "
                    "stated bucket, identified by the gene-modality-category "
                    "composition the slice declares.",
                ),
            ),
        ),
    )

    bucket_member: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the pinned file states membership in the "
                    "bucket: true where the file states 1, false where it "
                    "states 0.",
                ),
            ),
        ),
    )
