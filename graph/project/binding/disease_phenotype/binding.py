"""Bind the resolved pair rows to the disease_phenotype record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.disease_phenotype.node import DiseasePhenotypeNode
from project.relation.derived.disease_phenotype_pairs.relation import (
    DiseasePhenotypePairs,
)


disease_phenotype_binding = node_binding(
    target=DiseasePhenotypeNode,
    rows=DiseasePhenotypePairs.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.pair,
        properties=DiseasePhenotypeNode(),
    ),
    name="disease_phenotype_pairs_associations",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disease_phenotype_pairs relation fulfils the "
                "disease_phenotype use as the platform's clinical-sign "
                "entry: each pair row supplies one record, keyed by the "
                "disease CURIE and the phenotype CURIE joined by vertical "
                "bars, covering every (disease, phenotype) pair the "
                "pinned HPO annotation file's annotations resolve to "
                "through the disease namespace's stated cross-references, "
                "with the number of annotation rows supporting the pair; "
                "an annotation whose disease identifier matches no stated "
                "cross-reference supplies no record.",
                limitations=(
                    Limitation(
                        "The published dataset states 168,445 pairs, "
                        "measured against the published dataset — a "
                        "reference, not an input; this binding asserts "
                        "144,654 pairs. The released join additionally "
                        "resolves against the obsolete cross-references "
                        "donated to merged terms, which this index's "
                        "disease side does not state; the shortfall is "
                        "that donated-xref population, and the disease "
                        "side moves with the disease namespace's "
                        "resolution. The file's ORPHA annotations drop "
                        "out as they do in the published rows (OMIM and "
                        "DECIPHER only), and the release's dead MONDO "
                        "branch — whose absence the relation states — "
                        "contributes nothing here.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One disease_phenotype_pairs row produces one "
                    "disease_phenotype record.",
                ),
            ),
        ),
    ),
)