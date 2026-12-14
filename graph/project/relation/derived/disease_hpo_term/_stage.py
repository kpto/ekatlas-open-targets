"""The phenotype-term rows and the joins the disease_hpo index composes.

The pinned HPO full export's class terms are filtered to the ones the export
does not obsolete, flattened to the index shape — the underscore CURIE the
term's URL carries, the label, the definition — and joined with the two
things the export states about the same terms: the identifiers the
stated-identifiers operation reads (the hasAlternativeId values as
alternative identifiers, the deduplicated cross-references) and the is_a
parents (the export's other relations dropped, as the release drops them).
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.expression.curie import curie
from project.modules.collect_grouped_values import collect_grouped_values
from project.modules.stated_identifiers import stated_identifiers
from project.relation.source.hp_edge import HpEdge
from project.relation.source.hp_node import HpNode

hp_node_rows = HpNode.row_source().where(
    lambda node: node.type.alter_rows().drop_null().equals("CLASS")
    .and_(
        node.meta.extract(lambda meta: meta.deprecated)
        .default_to(False)
        .not_(),
    ),
)

hp_identifier_rows = hp_node_rows.custom_op(stated_identifiers)

hp_isa_rows = HpEdge.row_source().where(
    lambda edge: edge.pred.alter_rows().drop_null().equals("is_a"),
)


class HpIsaParentPairs(Stage(hp_isa_rows)):
    options = StageOptions(
        name="hp_isa_parent_pairs",
        definition=Definition(
            grain=(
                "one row per is_a edge the pinned HPO full export states, "
                "both sides' identifiers as the export's URL last segments"
            ),
            identity=("term", "value"),
        ),
    )
    term = computed_field(
        hp_isa_rows.shape.sub.alter_rows().drop_null().custom_op(curie),
        meaning=Omitted,
    )
    value = computed_field(
        hp_isa_rows.shape.obj.alter_rows().drop_null().custom_op(curie),
        meaning=Omitted,
    )


hp_parent_rows = HpIsaParentPairs.row_source().custom_op(
    collect_grouped_values,
)

hp_core_rows = hp_node_rows.join(
    hp_identifier_rows,
    on=lambda node, ident: (
        node.id.alter_rows().drop_null(),
        ident.id,
    ),
    how="inner",
)


class HpTermRows(Stage(hp_core_rows)):
    options = StageOptions(
        name="hp_term_rows",
        definition=Definition(
            grain=(
                "one row per class term the pinned HPO full export states "
                "and does not obsolete, with the identifiers the export "
                "states for it"
            ),
            identity=("term",),
        ),
    )
    term = computed_field(
        hp_core_rows.shape.left.extract(lambda node: node.id)
        .alter_rows().drop_null().custom_op(curie),
        meaning=Omitted,
    )
    name = computed_field(
        hp_core_rows.shape.left.extract(lambda node: node.lbl),
        meaning=Omitted,
    )
    description = computed_field(
        hp_core_rows.shape.left
        .extract(lambda node: node.meta)
        .extract(lambda meta: meta.definition)
        .extract(lambda definition: definition.val),
        meaning=Omitted,
    )
    db_xrefs = computed_field(
        hp_core_rows.shape.right.extract(
            lambda ident: ident.db_xrefs,
        ),
        meaning=Omitted,
    )
    alternative_ids = computed_field(
        hp_core_rows.shape.right.extract(
            lambda ident: ident.alternative_ids,
        ),
        meaning=Omitted,
    )


hp_full_rows = HpTermRows.row_source().join(
    hp_parent_rows,
    on=lambda core, parents: (core.term, parents.term),
    how="left",
)