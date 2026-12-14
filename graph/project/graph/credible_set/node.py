"""The platform's credible-set record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class CredibleSetNode(Node):

    options = NodeOptions(
        name="credible_set",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one validated credible set as the platform's record "
                "of fine-mapped candidate regions: the record a researcher "
                "reaches when asking which sets the pinned validated index "
                "states for a study's locus, and from which the set's "
                "member variants are followed.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "validated index states this set; it asserts no "
                        "causal, mechanistic or clinical claim, and no "
                        "disease or publication — the study index that "
                        "would name them is absent from this mirror."
                    ),
                    Limitation(
                        "The record is keyed by the index's own identifier, "
                        "not a platform accession re-derived here; the "
                        "index states no confidence class on any row, and "
                        "the replication and trans-QTL flags the published "
                        "dataset adds are annotation this mirror does not "
                        "re-run."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A credible-set record is one fine-mapped candidate "
                    "region the pinned validated index states for one "
                    "study's locus, standing for the locus, lead variant, "
                    "fine-mapping method, purity and quality-control flags "
                    "the index gives it."
                ),
            ),
        ),
    )