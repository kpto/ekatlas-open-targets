"""The platform's UniProt variants evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class UniProtVariantEvidenceNode(Node):

    options = NodeOptions(
        name="uniprot_variant_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned UniProt variants evidence statement as the "
                "platform's record of curated protein-variant evidence: the "
                "record a researcher reaches when asking what the UniProt "
                "curation states about a protein-disease-variant statement.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this curated statement; it asserts no "
                        "causal, mechanistic or clinical claim."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "protein accession, mapped MONDO identifier, source "
                        "disease identifier, variant identifier, rs "
                        "identifier and cited publications, not by a "
                        "platform accession; rows sharing a composition are "
                        "not distinguishable, and the record carries no "
                        "score, no direction and no mapping of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A UniProt variants evidence record is one distinct "
                    "curated statement the pinned file states for a protein, "
                    "a disease and a variant, with the confidence and cited "
                    "publications the file gives it."
                ),
            ),
        ),
    )