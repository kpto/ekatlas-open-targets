"""The platform's cancer biomarker evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class CancerBiomarkerEvidenceNode(Node):

    options = NodeOptions(
        name="cancer_biomarker_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned cancer biomarker association as the "
                "platform's record of cancer-biomarker evidence: the record "
                "a researcher reaches when asking what the biomarker "
                "curation states about a biomarker-gene-tumour type-drug "
                "association.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this biomarker association; it asserts "
                        "no causal, mechanistic or clinical claim, and the "
                        "file's evidence-level vocabulary is its own."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "biomarker name, gene symbol, primary tumour type, "
                        "drug and alteration, not by a platform accession; "
                        "rows sharing a composition are not distinguishable, "
                        "and the record carries no score, no direction, no "
                        "split alteration lists and no resolved disease "
                        "identity of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A cancer biomarker evidence record is one distinct "
                    "biomarker association the pinned file states for a "
                    "biomarker, a gene, a tumour type, a drug and an "
                    "alteration, with the evidence level and source the file "
                    "gives it."
                ),
            ),
        ),
    )