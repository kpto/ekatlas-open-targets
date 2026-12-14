"""Terms annotated with the cross-reference equivalence verdict."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.modules.coalesce_by_cross_reference import (
    coalesce_by_cross_reference,
)
from project.relation.derived.label_resolved_ontology_term.relation import (
    LabelResolvedOntologyTerm,
)
from project.relation.source.efo_node import EfoNode

resolution_rows = LabelResolvedOntologyTerm.row_source().join(
    EfoNode.row_source(),
    on=lambda resolved, node: (resolved.url, node.id),
    how="inner",
).custom_op(coalesce_by_cross_reference)


class XrefResolvedOntologyTerm(DerivedRelation(resolution_rows)):
    options = DerivedRelationOptions(
        name="xref_resolved_ontology_term",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per label-resolved term, stating its "
                    "cross-reference equivalence verdict"
                ),
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State which active terms the pinned snapshot's ontologies "
                    "equate by cross-reference, and by which survivor: a term "
                    "whose cross-reference names another term's ontology "
                    "identifier is that term; terms sharing a fine-grained "
                    "cross-reference and an exact name are the same term, "
                    "unless the shared code is a hub carried by more than "
                    "forty terms or the group bridges two terms of one "
                    "ontology. Only efo, mondo, hp, orphanet and oba take "
                    "part; the same curated priority that settles label "
                    "collisions names each group's survivor.",
                    limitations=(
                        Limitation(
                            "The reference resolution also separates terms by "
                            "the subclass hierarchy — a term that is an "
                            "ancestor of its equivalent, and measurement "
                            "terms kept apart from what they measure, are "
                            "protected there. Those guards read the graph of "
                            "links, outside this resolution's field of view; "
                            "ten terms the reference protects are superseded "
                            "here (nine ancestor-related pairs, one "
                            "measurement pair), so the namespace omits them "
                            "while asserting no term the reference drops."
                        ),
                        Limitation(
                            "Equivalence is proposed by shared identifiers "
                            "and corroborated by names; a term neither "
                            "cross-referenced nor name-corroborated stays "
                            "distinct however similar it looks."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one label-resolved term; a superseded row "
                        "names its group's survivor, and no two members of a "
                        "superseding group share an ontology.",
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        resolution_rows.shape.term,
        definition=FieldDefinition("The term's CURIE."),
        meaning=Omitted,
    )
    url = computed_field(
        resolution_rows.shape.url,
        definition=FieldDefinition("The term's full URL."),
        meaning=Omitted,
    )
    label = computed_field(
        resolution_rows.shape.label,
        definition=FieldDefinition("The term's label as the graph states it."),
        meaning=Omitted,
    )
    superseded = computed_field(
        resolution_rows.shape.superseded,
        definition=FieldDefinition(
            "Whether a resolution supersedes this term, by label or by "
            "cross-reference equivalence.",
        ),
        meaning=Omitted,
    )
    superseded_by = computed_field(
        resolution_rows.shape.superseded_by,
        definition=FieldDefinition(
            "The surviving term's CURIE when this term is superseded; absent "
            "otherwise.",
        ),
        meaning=Omitted,
    )