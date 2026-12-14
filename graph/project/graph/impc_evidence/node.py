"""The platform's IMPC animal-model evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ImpcEvidenceNode(Node):

    options = NodeOptions(
        name="impc_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned IMPC model-disease similarity statement as "
                "the platform's record of animal-model evidence: the record "
                "a researcher reaches when asking what the IMPC summary "
                "states about a mouse model's gene and a disease.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this similarity; it asserts no causal, "
                        "mechanistic or clinical claim, and the similarity "
                        "score is the file's own 0-100 phenotype-similarity "
                        "metric, not a calibrated disease-target score."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "model identifier, disease identifier and marker "
                        "identifier, not by a platform accession; it carries "
                        "mouse-model identities with no human gene "
                        "resolution, no model phenotypes and no literature of "
                        "its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An IMPC evidence record is one model-disease similarity "
                    "statement the pinned file states, with the average and "
                    "maximum normalised similarity the file gives it."
                ),
            ),
        ),
    )