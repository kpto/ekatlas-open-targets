"""The platform's variant record: a variant index entry."""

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


class VariantNode(Node):

    options = NodeOptions(
        name="variant",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a genomic variant as the platform's variant index "
                "entry: the record a researcher reaches when evidence names "
                "a variant's genomic location and alleles.",
                limitations=(
                    Limitation(
                        "A variant record's existence asserts index "
                        "membership among the variant names the present "
                        "sources state. Its AlphaMissense annotation is "
                        "the pinned AlphaMissense files' pathogenicity "
                        "prediction for the selected transcript; the "
                        "record asserts nothing about the variant's "
                        "consequence, allele frequencies or clinical "
                        "significance, and the other predictor "
                        "annotations the published release carries need "
                        "assets or runs this mirror does not."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A variant is one genomic location with its stated "
                    "alleles, identified by the coordinate composition the "
                    "sources name."
                ),
            ),
        ),
    )

    alpha_missense_score: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The maximum AlphaMissense pathogenicity score the "
                    "pinned files state for the variant, in [0, 1]: "
                    "higher means more likely pathogenic. Null where no "
                    "pinned file predicts the variant.",
                ),
            ),
        ),
    )
    alpha_missense_prediction: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The AlphaMissense classification of the selected "
                    "prediction: likely_pathogenic, ambiguous or "
                    "likely_benign. Null where no pinned file predicts "
                    "the variant.",
                ),
            ),
        ),
    )
    alpha_missense_transcript: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The Ensembl transcript identifier the selected "
                    "prediction came from, with the file's version "
                    "suffix. Null where no pinned file predicts the "
                    "variant.",
                ),
            ),
        ),
    )
