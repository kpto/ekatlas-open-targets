"""The platform's Genomics England evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class GenomicsEnglandEvidenceNode(Node):

    options = NodeOptions(
        name="genomics_england_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned PanelApp gene-list entry as the "
                "platform's record of genomics-england evidence: the record "
                "a researcher reaches when asking what PanelApp states about "
                "a gene in a panel, at whatever evidence tier the list "
                "states it.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "gene list states this gene-in-panel entry; it "
                        "asserts no causal, mechanistic or clinical claim, "
                        "and the entry may sit in the 'red' tier the "
                        "published dataset excludes, so a record does not "
                        "assert that the gene-disease association is "
                        "supported."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "gene symbol and panel identifier, not by a platform "
                        "accession; it carries the file's own semicolon-"
                        "joined phenotype text — no split phenotype, no "
                        "disease identity and no score."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A genomics-england evidence record is one gene stated "
                    "for one PanelApp panel, with the evidence tier, panel "
                    "version and status, phenotypes and modes the list gives "
                    "it."
                ),
            ),
        ),
    )