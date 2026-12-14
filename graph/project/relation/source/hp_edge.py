"""The hierarchy links the pinned HPO full export states."""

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

from project.asset.hp_full import HpFull


class HpEdge(SourceRelation[HpFull]):
    options = SourceRelationOptions(
        name="hp_edge",
        contract=Contract(
            definition=Definition(
                grain="one row per edge the pinned HPO full export states",
                identity=("sub", "pred", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the relations the HPO full export draws between "
                    "its nodes: the hierarchy the phenotype-term index's "
                    "parents are read from.",
                    limitations=(
                        Limitation(
                            "Sub- and object-side identifiers are full "
                            "URLs; the export does not restate CURIEs."
                        ),
                        Limitation(
                            "The export states the edges it draws; a term's "
                            "absent link is silence, not a declared "
                            "negative."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "This export states is_a edges with the bare "
                        "predicate name 'is_a' and its other predicates "
                        "(part-of, relationships) as full URIs."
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