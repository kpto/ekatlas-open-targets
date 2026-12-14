"""Bind the sequence-term rows to the sequence-term record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.sequence_term.node import SequenceTermNode
from project.relation.derived.so_term.relation import SoTerm


sequence_term_binding = node_binding(
    target=SequenceTermNode,
    rows=SoTerm.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.term,
        properties=SequenceTermNode(),
    ),
    name="so_term_sequence_terms",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The so_term relation fulfils the sequence-term use as the "
                "platform's sequence-feature vocabulary: each labelled "
                "class row supplies one record, keyed by the term's CURIE, "
                "covering every class the pinned export states with a "
                "label; a node without a label, or a property node, "
                "supplies no record.",
                limitations=(
                    Limitation(
                        "The 2,620 records equal the published reference "
                        "lookup's row count, measured against the published "
                        "dataset — a reference, not an input; the record "
                        "set carries none of the export's obsolescence or "
                        "alternative-identifier information, and its keys "
                        "are the URL's last-segment spelling of the "
                        "namespace, not the published dataset's colon "
                        "spelling."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One so_term row produces one sequence-term record.",
                ),
            ),
        ),
    ),
)