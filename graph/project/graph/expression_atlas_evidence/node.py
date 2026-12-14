"""The platform's Expression Atlas evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ExpressionAtlasEvidenceNode(Node):

    options = NodeOptions(
        name="expression_atlas_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned Expression Atlas differential-expression "
                "statement as the platform's record of expression "
                "evidence: the record a researcher reaches when asking "
                "what the export states about a gene, a disease and a "
                "study contrast.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "export states this differential-expression "
                        "statement; it asserts no causal, mechanistic or "
                        "clinical claim, and no direction of effect the "
                        "export does not state."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "Ensembl gene, mapped disease identifier, study "
                        "identifier and contrast, not by a platform "
                        "accession; it carries no resolved disease "
                        "identity, no score and no direction of its own, "
                        "and the two rows sharing one composition are not "
                        "distinguishable."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An Expression Atlas evidence record is one "
                    "differential-expression statement the pinned export "
                    "states for a gene, a disease and a study contrast, "
                    "with the statistic, fold change, percentile rank, "
                    "confidence and citations the export gives it."
                ),
            ),
        ),
    )
