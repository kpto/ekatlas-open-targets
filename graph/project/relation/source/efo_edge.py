"""The hierarchy links the pinned EFO-OTAR-slim graph states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.efo_otar_slim import EfoOtarSlim


class EfoEdge(SourceRelation[EfoOtarSlim]):
    options = SourceRelationOptions(
        name="efo_edge",
        contract=Contract(
            definition=Definition(
                grain="one row per edge the pinned slim graph states",
                identity=("sub", "pred", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the relations the graph draws between its nodes: "
                    "the subclass hierarchy and the part-whole links the "
                    "disease namespace's structure is read from.",
                    limitations=(
                        Limitation(
                            "Sub- and object-side identifiers are full URLs; "
                            "the graph does not restate CURIEs."
                        ),
                        Limitation(
                            "The graph states the edges it draws; a term's "
                            "absent link is silence, not a declared negative."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "This snapshot states is_a edges with the bare "
                        "predicate name 'is_a' and its other predicates "
                        "(part-of, sub-property) as full URIs.",
                    ),
                ),
            ),
        ),
    )

    sub: Field[str] = field(
        definition=FieldDefinition("The edge's subject node URL."),
        meaning=Omitted,
    )
    pred: Field[str] = field(
        definition=FieldDefinition("The edge's predicate."),
        meaning=Omitted,
    )
    obj: Field[str] = field(
        definition=FieldDefinition("The edge's object node URL."),
        meaning=Omitted,
    )