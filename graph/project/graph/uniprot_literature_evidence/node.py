"""The platform's UniProt literature evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class UniProtLiteratureEvidenceNode(Node):

    options = NodeOptions(
        name="uniprot_literature_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned UniProt literature statement as the "
                "platform's record of curated protein-disease literature: "
                "the record a researcher reaches when asking what the "
                "UniProt curation states about a protein and a disease.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this curated statement; it asserts no "
                        "causal, mechanistic or clinical claim."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "protein accession, mapped disease identifier, "
                        "source disease identifier and disease label, not "
                        "by a platform accession; it carries no resolved "
                        "target or disease identity, no score and no "
                        "direction of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A UniProt literature evidence record is one curated "
                    "statement the pinned file states for a protein and a "
                    "disease, with the confidence and cited publications "
                    "the file gives it."
                ),
            ),
        ),
    )
