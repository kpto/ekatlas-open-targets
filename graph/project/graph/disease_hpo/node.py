"""The platform's disease_hpo record: a phenotype-term index entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class DiseaseHpoNode(Node):

    options = NodeOptions(
        name="disease_hpo",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a phenotype term as the platform's phenotype-term "
                "index entry: the record a researcher follows when "
                "evidence names a phenotype and its definition, parents "
                "and identifiers are needed.",
                limitations=(
                    Limitation(
                        "A disease_hpo record's existence asserts index "
                        "membership in the pinned HPO full export; it "
                        "asserts nothing about the term's current HPO "
                        "content, its clinical scope, or that the term is "
                        "a human phenotype term at all — the export embeds "
                        "the ontologies HPO imports, and the dataset's "
                        "'HPO subset' name understates that scope.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A disease_hpo term is one class of the pinned HPO "
                    "full export, identified by its underscore CURIE.",
                ),
            ),
        ),
    )