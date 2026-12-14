"""The platform's cancer gene census evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class CancerGeneCensusEvidenceNode(Node):

    options = NodeOptions(
        name="cancer_gene_census_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned cancer gene census statement as the "
                "platform's record of cancer-gene-census evidence: the "
                "record a researcher reaches when asking what the census "
                "archive states about a gene-disease statement.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "archive states this gene-disease statement; it "
                        "asserts no causal, mechanistic or clinical claim."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "Ensembl gene, mapped MONDO identifier, datasource "
                        "label and study identifier, not by a platform "
                        "accession; rows sharing a composition are not "
                        "distinguishable, and the record carries the "
                        "archive's own resource score — whose provenance the "
                        "archive does not document — plus no direction and no "
                        "per-consequence sample counts of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A cancer gene census evidence record is one gene-disease "
                    "statement the pinned archive states, with the resource "
                    "score and cited publications the archive gives it."
                ),
            ),
        ),
    )