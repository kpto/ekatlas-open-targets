"""The platform's Gene2Phenotype evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class Gene2PhenotypeEvidenceNode(Node):

    options = NodeOptions(
        name="gene2phenotype_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one Gene2Phenotype curation entry as the platform's "
                "evidence record: the record a researcher reaches when "
                "asking what the consortium curates about a gene and "
                "disease pair.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "panel files state this curation entry; it asserts "
                        "no causal, mechanistic or clinical claim beyond "
                        "the curation's own confidence category and "
                        "consequences."
                    ),
                    Limitation(
                        "The record is keyed by the Gene2Phenotype "
                        "accession the files state; it carries no resolved "
                        "target or disease identity, no score derived from "
                        "the confidence category, and no direction of "
                        "effect."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A Gene2Phenotype evidence record is one curated "
                    "gene-disease pair, with the confidence, consequences, "
                    "mechanism, panel membership and publications the "
                    "curation states."
                ),
            ),
        ),
    )
