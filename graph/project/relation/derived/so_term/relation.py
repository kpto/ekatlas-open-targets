"""The sequence-feature terms the pinned Sequence Ontology export keeps."""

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

from project.expression.curie import curie
from project.relation.source.so_node import SoNode

so_term_rows = SoNode.row_source().where(
    lambda node: node.type.alter_rows().drop_null().equals("CLASS")
    .and_(
        node.lbl.alter_rows().drop_null()
        .equals(node.lbl.alter_rows().drop_null())
    )
)


class SoTerm(DerivedRelation(so_term_rows)):
    options = DerivedRelationOptions(
        name="so_term",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per class the pinned Sequence Ontology export "
                    "states with a label"
                ),
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the sequence-feature terms the pinned Sequence "
                    "Ontology export keeps: every class it states with a "
                    "label, named by the CURIE its URL carries — the "
                    "platform's sequence-term lookup.",
                    limitations=(
                        Limitation(
                            "The reference lookup's namespace test — the "
                            "URL contains 'SO_' — is not restated here: in "
                            "this snapshot every labelled class URL carries "
                            "an SO_ segment, so the two scopes agree, but a "
                            "future export could carry a labelled class "
                            "from another namespace and this relation would "
                            "state it."
                        ),
                        Limitation(
                            "The export's own metadata marks 211 of these "
                            "terms deprecated; the lookup states them as "
                            "terms, restates no obsolescence and publishes "
                            "no replacement identity."
                        ),
                        Limitation(
                            "The lookup names each term with the URL's "
                            "last segment — the underscore dialect "
                            "(SO_0005854); the published reference lookup "
                            "states the same namespace in the colon "
                            "dialect (SO:0005854). The two are one "
                            "namespace in two spellings, and this relation "
                            "restates neither as the other."
                        ),
                        Limitation(
                            "The lookup carries no hierarchy, definitions "
                            "or relations: the export states them and this "
                            "slice reads none of them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one labelled class of the pinned "
                        "snapshot; its CURIE is the last path segment of "
                        "its URL.",
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        so_term_rows.shape.id.alter_rows().drop_null().custom_op(curie),
        definition=FieldDefinition("The term's CURIE."),
        meaning=Omitted,
    )
    label = computed_field(
        so_term_rows.shape.lbl,
        definition=FieldDefinition(
            "The term's label as the export states it.",
        ),
        meaning=Omitted,
    )