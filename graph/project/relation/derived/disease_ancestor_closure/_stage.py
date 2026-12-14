"""The lineage-seed mechanics: the namespace's direct is_a links, and the
namespace's terms linked to themselves, flat under one meaning."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.derived.coalesced_ontology_term.relation import (
    CoalescedOntologyTerm,
)
from project.relation.source.efo_edge import EfoEdge

isa_edges = EfoEdge.row_source().where(
    lambda edge: edge.pred.alter_rows().drop_null().equals("is_a")
)

subject_rows = isa_edges.join(
    CoalescedOntologyTerm.row_source(),
    on=lambda edge, term: (edge.sub, term.url),
    how="inner",
)

namespace_terms = CoalescedOntologyTerm.row_source()


class IsaEdgeSubjects(Stage(subject_rows)):
    options = StageOptions(
        name="isa_edge_subjects",
        definition=Definition(
            grain=(
                "one row per is_a edge of the pinned graph whose subject "
                "is a namespace term"
            ),
            identity=("subject_term", "obj_url"),
        ),
    )

    subject_term = computed_field(
        subject_rows.shape.right.extract(lambda term: term.term),
        meaning=Omitted,
    )
    obj_url = computed_field(
        subject_rows.shape.left.extract(lambda edge: edge.obj),
        meaning=Omitted,
    )


object_rows = IsaEdgeSubjects.row_source().join(
    namespace_terms,
    on=lambda subject, term: (subject.obj_url, term.url),
    how="inner",
)


class DirectIsaLinks(Stage(object_rows)):
    options = StageOptions(
        name="direct_isa_links",
        definition=Definition(
            grain=(
                "one row per is_a edge of the pinned graph whose subject "
                "and object are both namespace terms"
            ),
            identity=("term", "ancestor"),
        ),
    )

    term = computed_field(
        object_rows.shape.left.extract(
            lambda subject: subject.subject_term,
        ),
        meaning=Omitted,
    )
    ancestor = computed_field(
        object_rows.shape.right.extract(lambda term: term.term),
        meaning=Omitted,
    )


class NamespaceSelfLinks(Stage(namespace_terms)):
    options = StageOptions(
        name="namespace_self_links",
        definition=Definition(
            grain="one row per namespace term, the term linked to itself",
            identity=("term",),
        ),
    )

    term = computed_field(
        namespace_terms.shape.term,
        meaning=Omitted,
    )
    ancestor = computed_field(
        namespace_terms.shape.term,
        meaning=Omitted,
    )
