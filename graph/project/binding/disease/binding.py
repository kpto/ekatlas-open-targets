"""Bind the coalesced ontology terms to the disease record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.disease.node import DiseaseNode
from project.relation.derived.coalesced_ontology_term.relation import (
    CoalescedOntologyTerm,
)


disease_binding = node_binding(
    target=DiseaseNode,
    rows=CoalescedOntologyTerm.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.term,
        properties=DiseaseNode(),
    ),
    name="coalesced_ontology_term_diseases",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The coalesced_ontology_term relation fulfils the disease use "
                "as the platform's term namespace: each surviving term row "
                "supplies one disease record, keyed by the term's CURIE, "
                "covering every term the pinned snapshot keeps after "
                "same-label and cross-reference resolution; a term the source "
                "obsoletes or either resolution supersedes supplies no "
                "record.",
                limitations=(
                    Limitation(
                        "The coverage is the pinned snapshot's after both "
                        "declared resolutions; the reference's hierarchy "
                        "guards remain undeclared, so ten terms the "
                        "reference protects are absent here — the namespace "
                        "is a strict, documented subset of the reference's.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One coalesced term row produces one disease record.",
                ),
            ),
        ),
    ),
)