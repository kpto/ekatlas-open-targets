"""Bind the GO term rows to the GO term record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.go_term.node import GoTermNode
from project.relation.derived.go_term.relation import GoTerm


go_term_binding = node_binding(
    target=GoTermNode,
    rows=GoTerm.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.term.alter_rows().drop_null(),
        properties=GoTermNode(),
    ),
    name="go_term_go_terms",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_term relation fulfils the term use as the "
                "platform's function-and-process vocabulary: each term "
                "row supplies one record, keyed by the term's GO "
                "identifier as the pinned file states it, covering every "
                "term stanza the file states — the 10,248 obsolete terms "
                "the release's reference index keeps, and this record "
                "set keeps with them; a row without the term identifier "
                "the file states supplies no record.",
                limitations=(
                    Limitation(
                        "The 48,340 records equal the published "
                        "reference dataset's row count, measured against "
                        "the published dataset — a reference, not an "
                        "input; the published dataset additionally "
                        "publishes alternative identifiers, five named "
                        "relationship columns and the computed ancestors "
                        "and descendants closure under a same-namespace "
                        "policy, and the record set carries none of "
                        "them.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One go_term row produces one GO term record.",
                ),
            ),
        ),
    ),
)