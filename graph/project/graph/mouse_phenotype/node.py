"""The platform's mouse-phenotype record: an IMPC model annotation entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class MousePhenotypeNode(Node):

    options = NodeOptions(
        name="mouse_phenotype",
        meaning=Meaning(
            purpose=Purpose(
                "Carry an IMPC mouse-model annotation as the platform's "
                "mouse phenotype evidence entry: the record a researcher "
                "follows from a mouse model to the phenotypes IMPC "
                "observed for it.",
                limitations=(
                    Limitation(
                        "A mouse-phenotype record's existence asserts that "
                        "the pinned IMPC file states the annotation; it "
                        "asserts nothing about the phenotypes' human "
                        "relevance, the model's gene orthology or "
                        "literature support, which this slice resolves to "
                        "no target and cites no source."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A mouse-phenotype record is one IMPC mouse-model "
                    "annotation, identified by the model accession the "
                    "file states.",
                ),
            ),
        ),
    )