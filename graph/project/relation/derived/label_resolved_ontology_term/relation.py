"""Live terms annotated with same-label supersession."""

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

from project.modules.supersede_label_collisions import (
    supersede_label_collisions,
)
from project.relation.derived.live_ontology_term.relation import (
    LiveOntologyTerm,
)

resolved_rows = LiveOntologyTerm.row_source().custom_op(
    supersede_label_collisions,
)


class LabelResolvedOntologyTerm(DerivedRelation(resolved_rows)):
    options = DerivedRelationOptions(
        name="label_resolved_ontology_term",
        contract=Contract(
            definition=Definition(
                grain="one row per live term, stating its label resolution",
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State which live terms the pinned snapshot's same-label "
                    "collisions supersede, and by which survivor: terms that "
                    "share a label are one term, and the curated ontology "
                    "priority — mondo before efo before oba before orphanet "
                    "before hp, every other ontology last — names the "
                    "survivor.",
                    limitations=(
                        Limitation(
                            "The priority table is consortium policy; the "
                            "source graph states no such order. It decides "
                            "who survives a label collision, not whether the "
                            "terms are one disease."
                        ),
                        Limitation(
                            "Equal-priority ties resolve by CURIE order here; "
                            "the reference implementation leaves them to its "
                            "sort's stability, so the two can disagree on a "
                            "tie."
                        ),
                        Limitation(
                            "Only identical labels collide; terms the "
                            "ontologies equate by cross-reference or by "
                            "definition are untouched by this resolution."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one live term; a superseded row names the "
                        "surviving term's CURIE, and no term supersedes "
                        "itself.",
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        resolved_rows.shape.term,
        definition=FieldDefinition("The term's CURIE."),
        meaning=Omitted,
    )
    url = computed_field(
        resolved_rows.shape.url,
        definition=FieldDefinition("The term's full URL."),
        meaning=Omitted,
    )
    label = computed_field(
        resolved_rows.shape.label,
        definition=FieldDefinition("The term's label as the graph states it."),
        meaning=Omitted,
    )
    superseded = computed_field(
        resolved_rows.shape.superseded,
        definition=FieldDefinition(
            "Whether a same-label collision supersedes this term.",
        ),
        meaning=Omitted,
    )
    superseded_by = computed_field(
        resolved_rows.shape.superseded_by,
        definition=FieldDefinition(
            "The survivor's CURIE when this term is superseded; absent "
            "otherwise.",
        ),
        meaning=Omitted,
    )