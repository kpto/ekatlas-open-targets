"""The platform's pharmacogenomics evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class PharmacogenomicsEvidenceNode(Node):

    options = NodeOptions(
        name="pharmacogenomics_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one ClinPGx genotype-response annotation, its "
                "curated phenotype reading and its resolved drug mention "
                "as the platform's evidence record: the record a "
                "researcher reaches when asking what the release states "
                "about how a genotype affects response to a drug.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the "
                        "pinned ClinPGx file states this annotation; it "
                        "asserts no clinical claim, and the curated "
                        "phenotype reading is the hand-maintained "
                        "lookup's claim, not ClinPGx's."
                    ),
                    Limitation(
                        "The drug's accession is a name-based resolution "
                        "against the pinned molecule index — exact, "
                        "case-folded, preferred names only, the greatest "
                        "accession where several molecules carry one "
                        "name — and a mention the index does not carry "
                        "resolves to no accession; the record carries no "
                        "direct-target inference, which the release "
                        "infers from a mechanism dataset this graph does "
                        "not re-derive."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition "
                        "of every field the binding relation states; it "
                        "carries no platform variant identity — the "
                        "genotype identifier stays as the source states "
                        "it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A pharmacogenomics evidence record is one ClinPGx "
                    "annotation reading for one drug name, with the "
                    "genotype, curated phenotype, evidence level and "
                    "resolved accession the sources and the pinned "
                    "molecule index give it."
                ),
            ),
        ),
    )
