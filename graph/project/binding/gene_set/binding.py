"""Bind the gene sets to the gene-set record."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Operation,
    Purpose,
    Selection,
    node_binding,
    value_expression,
)

from project.graph.gene_set.node import GeneSetNode
from project.relation.derived.gene_sets.relation import GeneSets

set_key: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


gene_set_binding = node_binding(
    target=GeneSetNode,
    rows=GeneSets.row_source(),
    bind=lambda row: NodeValues(
        build_key=set_key(
            row.source,
            value_expression("|"),
            row.term_id,
        ),
        properties=GeneSetNode(
            genes=row.genes,
        ),
    ),
    name="gene_sets",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gene_sets relation fulfils the gene-set use as the "
                "platform's record of term memberships: each row supplies "
                "one gene-set record, keyed by the declared composition of "
                "the annotation regime and the term identifier the pinned "
                "sources state, and carrying the genes the regime's source "
                "annotates to the term; the release publishes 24,439 gene "
                "sets — including its descendant-propagated memberships — "
                "so this binding asserts the 20,650 directly annotated "
                "sets the three pinned sources jointly state (20,074 GO "
                "and Reactome, 576 ChEMBL protein classes), a different "
                "claim from the release's publication, and the difference "
                "is stated, not reconciled.",
                limitations=(
                    Limitation(
                        "The release keys a gene set by the term identifier "
                        "alone under a source partition and carries each "
                        "term's propagated memberships, label, category and "
                        "parents; the key here is the declared composition "
                        "of regime and term, and the memberships are the "
                        "files' direct annotations only.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One gene-set row produces one gene-set record, and "
                    "the declared composition names all 20,650 sets the "
                    "three pinned annotation sources jointly state without "
                    "two rows colliding on one key.",
                ),
            ),
        ),
    ),
)
