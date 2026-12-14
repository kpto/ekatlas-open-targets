"""Bind the gene-level DepMap essentiality to the target record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.target_essentiality.node import TargetEssentialityNode
from project.relation.derived.depmap_gene_essentiality.relation import (
    DepmapGeneEssentiality,
)


depmap_essentiality_binding = node_binding(
    target=TargetEssentialityNode,
    rows=DepmapGeneEssentiality.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.ensembl_gene_id.alter_rows().drop_null(),
        properties=TargetEssentialityNode(
            is_essential=row.is_essential,
            models_stated=row.models_stated,
            most_negative_effect=row.most_negative_effect,
        ),
    ),
    name="depmap_gene_essentialities",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The depmap_gene_essentiality relation fulfils the "
                "target-essentiality use as the platform's CRISPR-screen "
                "assessment entry: each gene label the pinned effect matrix "
                "states supplies one record keyed by the Ensembl gene "
                "identifier the platform's resolution gives, carrying the "
                "models-stated count, the most-negative effect and the "
                "essentials membership the relation states. Coverage falls "
                "short where the label resolves to nothing: 13 of the "
                "file's 18,434 labels supply no record, and this binding "
                "supplies 18,421 records where the published reference "
                "table carries 18,453.",
            ),
            claims=(
                Claim(
                    "One essentiality record is produced per resolved gene "
                    "label; a label that resolves to no gene supplies no "
                    "record.",
                ),
            ),
        ),
    ),
)
