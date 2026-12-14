"""Bind the merged biosample rows to the biosample record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.biosample.node import BiosampleNode
from project.relation.derived.biosample_index.relation import BiosampleIndex


biosample_binding = node_binding(
    target=BiosampleNode,
    rows=BiosampleIndex.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id,
        properties=BiosampleNode(),
    ),
    name="biosample_index_biosamples",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The biosample_index relation fulfils the biosample use as "
                "the platform's biosample index: each merged row supplies "
                "one record, keyed by the identifier the merge states, "
                "covering every node the three pinned graphs state — the "
                "EFO graph only under the cell root — with the name, "
                "description, cross-references and synonyms the graphs "
                "state; a node the graphs do not state supplies no record.",
                limitations=(
                    Limitation(
                        "The published dataset states 35,594 rows, "
                        "measured against the published dataset — a "
                        "reference, not an input; this index's population "
                        "is the same three graphs merged the same way, so "
                        "its count is a comparison against that reference, "
                        "and its hierarchy columns (parents, children, "
                        "ancestors, descendants) are absent here, as the "
                        "relation states.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One biosample_index row produces one biosample record.",
                ),
            ),
        ),
    ),
)