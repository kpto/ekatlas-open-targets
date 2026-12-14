"""The platform's gene-set record."""

from ekatlas import (
    Array,
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class GeneSetNode(Node):

    options = NodeOptions(
        name="gene_set",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one term's gene set as the platform's gene-set "
                "record: the record a researcher reaches when asking "
                "which platform genes the pinned annotation sources "
                "annotate to a GO term, a human Reactome pathway or a "
                "ChEMBL protein class.",
                limitations=(
                    Limitation(
                        "A record asserts only that the pinned annotation "
                        "source states the annotations; it asserts no "
                        "functional, causal or therapeutic claim about any "
                        "member gene, and the release's descendant "
                        "propagation — its enrichment policy — is not "
                        "reproduced here, so a gene absent from a set is "
                        "not absent from the term's descendants."
                    ),
                    Limitation(
                        "The release's gene-set dataset additionally "
                        "covers ChEMBL target classes, read from an "
                        "archive this graph does not decode; the absence "
                        "of a record for a ChEMBL class is not a statement "
                        "about it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A gene-set record is one GO term or human Reactome "
                    "pathway with the genes the pinned annotation files "
                    "annotate to it within the platform's gene universe."
                ),
            ),
        ),
    )

    genes: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The deduplicated Ensembl gene accessions the pinned "
                    "annotation files annotate to the term.",
                ),
            ),
        ),
    )
