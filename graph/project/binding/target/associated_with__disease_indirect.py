"""Bind the pair-score rows under the disease lineages to the association edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
)

from project.graph.target.associated_with__disease import AssociatedWithEdge
from project.relation.derived.indirect_pair_score.relation import (
    IndirectPairScore,
)


indirect_association_binding = edge_binding(
    target=AssociatedWithEdge,
    rows=IndirectPairScore.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.append("::").append(row.target_id),
        source_build_key=row.target_id,
        target_build_key=row.disease_id,
        properties=AssociatedWithEdge(association_score=row.score),
    ),
    name="indirect_pair_score_associations",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The indirect_pair_score relation fulfils the association "
                "use as the platform's core claim at the propagated grain: "
                "each pair row the disease lineages supply one edge from "
                "the target record to the disease record, keyed by the "
                "pair of platform identifiers, carrying the pair's score "
                "under the lineages, covering every pair the two declared "
                "evidence streams and the is_a lineages support; the "
                "direct binding states the unpropagated view, and an edge "
                "here asserts that evidence about the disease itself or a "
                "disease below it supports the target, not evidence about "
                "the disease alone.",
                limitations=(
                    Limitation(
                        "The edges cover only the two declared evidence "
                        "streams and the is_a lineages of the namespace's "
                        "surviving terms; the reference's indirect view "
                        "aggregates about twenty datasources and states "
                        "11,684,065 pair rows against the 4,367,603 of "
                        "its direct view, a coverage shortfall a consumer "
                        "must be told."
                    ),
                    Limitation(
                        "The indirect fulfilment's caveat is part of what "
                        "the consumer must be told: propagation runs "
                        "upward only, and an edge's score blends the "
                        "disease's own evidence with everything "
                        "propagated from below without a marker of which "
                        "rows are which."
                    ),
                ),
            ),
            claims=(
                Claim("One pair row produces one association edge."),
            ),
        ),
    ),
)
