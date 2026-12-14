"""The platform's disease record: a term of the disease namespace."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class DiseaseNode(Node):

    options = NodeOptions(
        name="disease",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a disease or phenotype term as the platform's namespace "
                "entry: the record a researcher starts from when the platform "
                "is asked which targets are implicated in a disease.",
                limitations=(
                    Limitation(
                        "A disease record's existence asserts that the term "
                        "stands in the pinned namespace; it asserts nothing "
                        "about clinical scope, granularity, prevalence or "
                        "currency, and an ontology term is not a patient "
                        "population."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A disease is one term of the disease and phenotype "
                    "ontology, identified by its CURIE.",
                ),
            ),
        ),
    )