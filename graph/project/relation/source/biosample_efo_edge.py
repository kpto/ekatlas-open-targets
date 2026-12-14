"""The hierarchy links the pinned biosample EFO export states."""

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

from project.asset.biosample_ontologies import BiosampleOntologies


class BiosampleEfoEdge(SourceRelation[BiosampleOntologies]):
    options = SourceRelationOptions(
        name="biosample_efo_edge",
        contract=Contract(
            definition=Definition(
                grain="one row per edge the pinned biosample EFO export states",
                identity=("sub", "pred", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the relations the biosample EFO export draws "
                    "between its nodes: the hierarchy the export's terms "
                    "are read against when the cell root's descendants are "
                    "scoped.",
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
                        "predicate name 'is_a' and its part-of edges with "
                        "the full URI "
                        "'http://purl.obolibrary.org/obo/BFO_0000050'; its "
                        "other predicates are full URIs."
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