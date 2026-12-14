"""The platform's EVA evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class EvaEvidenceNode(Node):

    options = NodeOptions(
        name="eva_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned EVA export evidence statement as the "
                "platform's record of ClinVar variation evidence: the record "
                "a researcher reaches when asking what the EVA export states "
                "about a variant-gene-disease statement under either of the "
                "export's two datasource labels.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "export states this evidence row; it asserts no "
                        "causal, mechanistic or clinical claim, and the "
                        "stated significances include benign, uncertain and "
                        "conflicting classifications, so a record does not "
                        "assert that the association is supported."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "datasource label, ClinVar record, ClinVar variant, "
                        "Ensembl gene and mapped MONDO identifier, not by a "
                        "platform accession; rows sharing a composition are "
                        "not distinguishable, and the record carries no "
                        "score, no direction and no mapping of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "An EVA evidence record is one evidence statement the "
                    "pinned export states for a ClinVar record, variant, "
                    "gene and mapped disease, with the significances, "
                    "confidence, consequence and allele origins the export "
                    "gives it."
                ),
            ),
        ),
    )