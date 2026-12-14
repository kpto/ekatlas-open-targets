"""The terms the pinned EFO-OTAR-slim snapshot keeps live."""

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
from project.relation.source.efo_node import EfoNode

live_rows = EfoNode.row_source().where(
    lambda node: node.type.alter_rows().drop_null().equals("CLASS")
    .and_(node.meta.extract(lambda m: m.deprecated).default_to(False).not_())
)


class LiveOntologyTerm(DerivedRelation(live_rows)):
    options = DerivedRelationOptions(
        name="live_ontology_term",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per term the pinned slim graph states as a class "
                    "and its own meta does not obsolete"
                ),
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the terms the pinned disease and phenotype "
                    "ontology keeps live: every class the graph states, "
                    "except the ones its own meta obsoletes, named by the "
                    "CURIE its URL carries.",
                    limitations=(
                        Limitation(
                            "Liveness is the source's own statement; a term "
                            "the graph keeps live may still be superseded by "
                            "the resolutions declared over these rows."
                        ),
                        Limitation(
                            "Properties (relations) are not terms and are "
                            "outside this universe; the graph states them as "
                            "a different node kind."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one live class of the pinned snapshot; "
                        "its CURIE is the last path segment of its URL.",
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        live_rows.shape.id.alter_rows().drop_null().custom_op(curie),
        definition=FieldDefinition("The term's CURIE."),
        meaning=Omitted,
    )
    url = computed_field(
        live_rows.shape.id,
        definition=FieldDefinition("The term's full URL as the graph states it."),
        meaning=Omitted,
    )
    label = computed_field(
        live_rows.shape.lbl,
        definition=FieldDefinition("The term's label as the graph states it."),
        meaning=Omitted,
    )