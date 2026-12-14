"""Bind the canonical-chromosome gene rows to the target record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.target.node import TargetNode
from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)


target_binding = node_binding(
    target=TargetNode,
    rows=CanonicalChromosomeGene.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.stable_id.alter_rows().drop_null(),
        properties=TargetNode(),
    ),
    name="canonical_chromosome_gene_targets",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The canonical_chromosome_gene relation fulfils the target "
                "use as the platform's gene namespace: each row supplies one "
                "target record, keyed by the Ensembl stable identifier, "
                "covering every gene the pinned snapshot places on a "
                "canonical chromosome; a row without a stable identifier "
                "supplies no record.",
            ),
            claims=(
                Claim(
                    "One canonical-chromosome gene row produces one target "
                    "record.",
                ),
            ),
        ),
    ),
)