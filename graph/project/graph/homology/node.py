"""The platform's homology record: a human gene's homologue pair."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class HomologyNode(Node):

    options = NodeOptions(
        name="homology",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a human gene's homologue pair as the platform's "
                "homology entry: the record a researcher follows when a "
                "target is asked which genes in which species it is "
                "homologous to, and with what identity.",
                limitations=(
                    Limitation(
                        "A homology record's existence asserts that the "
                        "pinned Compara tables state the pair for a gene "
                        "of the platform's gene universe; it asserts "
                        "nothing about the pair's curated orthology, the "
                        "homologue gene's symbol, or functional "
                        "equivalence — the record states the accessions, "
                        "the homology type and the identity percentages "
                        "the tables state.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A homology pair is one human gene and one homologue "
                    "gene, identified by their Ensembl stable identifiers "
                    "joined by a vertical bar.",
                ),
            ),
        ),
    )