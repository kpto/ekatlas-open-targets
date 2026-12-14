"""The platform's disease_phenotype record: a disease-phenotype association."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class DiseasePhenotypeNode(Node):

    options = NodeOptions(
        name="disease_phenotype",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a disease-phenotype association as the platform's "
                "clinical-sign entry: the record a researcher follows when "
                "a disease is asked which phenotypes are annotated to it, "
                "and how strongly the annotations support each.",
                limitations=(
                    Limitation(
                        "A disease_phenotype record's existence asserts "
                        "that the pinned HPO annotation file states the "
                        "association and that it resolves onto the disease "
                        "namespace; it asserts nothing about the "
                        "association's clinical validity, frequency, onset "
                        "or the evidence's literature support — the "
                        "record states the association and its "
                        "annotation count, not an evidence struct.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A disease_phenotype association is one (disease, "
                    "phenotype) pair, identified by the disease-namespace "
                    "term and the phenotype CURIE joined by a vertical "
                    "bar.",
                ),
            ),
        ),
    )