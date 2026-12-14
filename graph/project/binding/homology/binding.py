"""Bind the anchored homology rows to the homology record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.homology.node import HomologyNode
from project.relation.derived.homology_pairs.relation import HomologyPairs


homology_binding = node_binding(
    target=HomologyNode,
    rows=HomologyPairs.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.pair,
        properties=HomologyNode(),
    ),
    name="homology_pairs_homologues",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The homology_pairs relation fulfils the homology use as "
                "the platform's homology entry: each anchored pair row "
                "supplies one record, keyed by the query gene's and the "
                "homologue gene's Ensembl stable identifiers joined by "
                "vertical bars, covering every homology pair the pinned "
                "Compara tables state for a gene of the platform's gene "
                "universe, restricted to the thirteen whitelisted "
                "homologue species, with the homology type, the "
                "high-confidence flag and the identity percentages the "
                "tables state; a pair whose human gene lies outside the "
                "gene universe supplies no record.",
                limitations=(
                    Limitation(
                        "The 3,817,240 records equal the published "
                        "dataset's row count, measured against the "
                        "published dataset — a reference, not an input: "
                        "the anchored pairs of the gene universe are "
                        "distinct by pair. The record set carries no "
                        "symbol — the release's query-symbol fallback is "
                        "stated by the relation, not reproduced — and no "
                        "priority score.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One homology_pairs row produces one homology record.",
                ),
            ),
        ),
    ),
)