"""The platform's FinnGen gene-burden evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class GeneBurdenFinngenEvidenceNode(Node):

    options = NodeOptions(
        name="gene_burden_finngen_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one pinned FinnGen variant-phenotype association as "
                "the platform's record of gene-burden evidence: the record a "
                "researcher reaches when asking what the FinnGen export "
                "states about a variant's association with a phenotype.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "file states this association; the file carries no "
                        "significance flag, so a record does not assert that "
                        "the association is significant evidence — the "
                        "published stream's significance policy is not "
                        "applied here."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition of "
                        "phenotype code and variant identifier, not by a "
                        "platform accession; it carries the file's own "
                        "phenotype code text with no disease identity, no "
                        "direction field and no human gene resolution of its "
                        "own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A FinnGen gene-burden evidence record is one "
                    "variant-phenotype association the pinned file states, "
                    "with the alleles, sample count, test and statistics the "
                    "file gives it."
                ),
            ),
        ),
    )