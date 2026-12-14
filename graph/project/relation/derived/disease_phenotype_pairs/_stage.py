"""The resolved annotations and the pair grouping disease_phenotype composes.

The HPO annotation file's rows are resolved onto the disease namespace: a
row's database identifier matches a cross-reference value the pinned
disease-namespace terms state, and the annotation resolves to the term that
states it — one annotation can fan out to several terms, and an annotation
whose identifier matches no term's cross-reference resolves to none. The
phenotype side is the file's HPO identifier in the release's underscore
spelling. The resolved rows are then counted per (disease, phenotype) pair.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.expression.curie import curie
from project.modules.count_pair_annotations import count_pair_annotations
from project.modules.explode_cross_references import explode_cross_references
from project.relation.derived.coalesced_ontology_term.relation import (
    CoalescedOntologyTerm,
)
from project.relation.source.efo_node import EfoNode
from project.relation.source.phenotype_hpoa_annotations import (
    PhenotypeHpoaAnnotations,
)

disease_xref_rows = (
    CoalescedOntologyTerm.row_source()
    .join(
        EfoNode.row_source(),
        on=lambda term, node: (term.url, node.id),
        how="inner",
    )
    .custom_op(explode_cross_references)
)

annotation_rows = PhenotypeHpoaAnnotations.row_source().join(
    disease_xref_rows,
    on=lambda annotation, pair: (
        annotation.database_id.alter_rows().drop_null(),
        pair.xref,
    ),
    how="inner",
)


class ResolvedAnnotations(Stage(annotation_rows)):
    options = StageOptions(
        name="resolved_phenotype_annotations",
        definition=Definition(
            grain=(
                "one row per HPO annotation file row whose disease "
                "identifier matches a cross-reference a disease-namespace "
                "term states, per matched term"
            ),
            identity=("disease", "phenotype"),
        ),
    )
    disease = computed_field(
        annotation_rows.shape.right.extract(lambda pair: pair.url)
        .custom_op(curie),
        meaning=Omitted,
    )
    phenotype = computed_field(
        annotation_rows.shape.left.extract(lambda annotation: annotation.hpo_id)
        .alter_rows().drop_null().replace(":", "_"),
        meaning=Omitted,
    )


pair_rows = ResolvedAnnotations.row_source().custom_op(count_pair_annotations)