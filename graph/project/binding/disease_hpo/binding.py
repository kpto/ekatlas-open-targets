"""Bind the phenotype-term rows to the disease_hpo record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.disease_hpo.node import DiseaseHpoNode
from project.relation.derived.disease_hpo_term.relation import DiseaseHpoTerm


disease_hpo_binding = node_binding(
    target=DiseaseHpoNode,
    rows=DiseaseHpoTerm.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.term,
        properties=DiseaseHpoNode(),
    ),
    name="disease_hpo_term_phenotype_terms",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disease_hpo_term relation fulfils the disease_hpo use "
                "as the platform's phenotype-term index: each term row "
                "supplies one record, keyed by the term's underscore CURIE, "
                "covering every class the pinned HPO full export states "
                "and does not obsolete — the Human Phenotype Ontology and "
                "the ontologies HPO imports — with the name, definition, "
                "cross-references, is_a parents and alternative "
                "identifiers the export states; an obsolete or property "
                "node supplies no record.",
                limitations=(
                    Limitation(
                        "The 32,180 records equal the published dataset's "
                        "row count, measured against the published dataset "
                        "— a reference, not an input: the export's 32,772 "
                        "class nodes less its 592 obsoleted ones. The "
                        "record set carries the export's full multi- "
                        "ontology scope under the dataset's 'HPO subset' "
                        "name, and states the alternative identifiers "
                        "under their own name rather than the release's "
                        "'obsoleteTerms' rename.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One disease_hpo_term row produces one disease_hpo "
                    "record.",
                ),
            ),
        ),
    ),
)