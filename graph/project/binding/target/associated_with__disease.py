"""Bind the pair-score rows to the association edge."""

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
from project.relation.derived.overall_pair_score.relation import (
    OverallPairScore,
)


association_binding = edge_binding(
    target=AssociatedWithEdge,
    rows=OverallPairScore.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.append("::").append(row.target_id),
        source_build_key=row.target_id,
        target_build_key=row.disease_id,
        properties=AssociatedWithEdge(association_score=row.score),
    ),
    name="overall_pair_score_associations",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The overall_pair_score relation fulfils the association "
                "use as the platform's core claim: each pair row supplies "
                "one edge from the target record to the disease record, "
                "keyed by the pair of platform identifiers, carrying the "
                "pair's integrated score, covering every pair the two "
                "declared evidence streams support; a pair the streams do "
                "not score supplies no edge, and the absence of an edge "
                "states nothing about the pair.",
                limitations=(
                    Limitation(
                        "The edges cover only the two declared evidence "
                        "streams — IntOGen and Gene2Phenotype — with the "
                        "disease identity each source stated, without "
                        "ontology propagation: the release's published "
                        "matrices aggregate about twenty datasources and "
                        "carry propagated views, so this binding asserts "
                        "6,472 pairs against the reference's 4,367,603, a "
                        "coverage shortfall a consumer must be told."
                    ),
                ),
            ),
            claims=(
                Claim("One pair row produces one association edge."),
            ),
        ),
    ),
)
