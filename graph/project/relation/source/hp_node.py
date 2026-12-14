"""The terms the pinned HPO full export states."""

from ekatlas import (
    Array,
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
    Struct,
    field,
)

from project.asset.hp_full import HpFull


class HpTermDefinition(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The definition text."),
        meaning=Omitted,
    )


class HpXref(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The cross-reference value."),
        meaning=Omitted,
    )


class HpBasicPropertyValue(Struct):
    pred: Field[str] = field(
        definition=FieldDefinition("The predicate URI."),
        meaning=Omitted,
    )
    val: Field[str] = field(
        definition=FieldDefinition("The stated value."),
        meaning=Omitted,
    )


class HpNodeMeta(Struct):
    definition: Field[HpTermDefinition] = field(
        definition=FieldDefinition(
            "The term's definition, when it states one.",
        ),
        meaning=Omitted,
    )
    xrefs: Field[Array[HpXref]] = field(
        definition=FieldDefinition("The term's cross-references."),
        meaning=Omitted,
    )
    basicPropertyValues: Field[Array[HpBasicPropertyValue]] = field(
        definition=FieldDefinition(
            "The term's basic property values, predicates and values as "
            "URIs.",
        ),
        meaning=Omitted,
    )
    deprecated: Field[bool] = field(
        definition=FieldDefinition(
            "Whether the source ontology obsoleted the term.",
        ),
        meaning=Omitted,
    )


class HpNode(SourceRelation[HpFull]):
    options = SourceRelationOptions(
        name="hp_node",
        contract=Contract(
            definition=Definition(
                grain="one row per node the pinned HPO full export states",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the terms of the pinned HPO full export exactly "
                    "as the export declares them — the Human Phenotype "
                    "Ontology and the ontologies HPO imports — as the raw "
                    "material of the platform's phenotype-term index.",
                    limitations=(
                        Limitation(
                            "The export embeds the ontologies HPO imports; "
                            "Uberon, GO, CHEBI, CL, PATO, PR, MPATH, NBO, "
                            "HsapDv and RO terms stand among its nodes, and "
                            "the export states no membership field."
                        ),
                        Limitation(
                            "Node identifiers are full URLs; the underscore "
                            "CURIE a consumer quotes is the URL's last "
                            "segment, which the export does not restate as "
                            "a field."
                        ),
                        Limitation(
                            "The meta members are optional per node; an "
                            "absent member is the source's silence, filled "
                            "here by nothing."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The export states one row per node identifier; a "
                        "node is either a class (a term) or a property (a "
                        "relation)."
                    ),
                    Claim(
                        "A term the source ontology obsoleted states its "
                        "obsolescence in its own meta; a term's alternative "
                        "identifiers are stated as basic property values "
                        "with the hasAlternativeId predicate."
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The node's full URL identifier."),
        meaning=Omitted,
    )
    lbl: Field[str] = field(
        definition=FieldDefinition("The node's label as the graph states it."),
        meaning=Omitted,
    )
    type: Field[str] = field(
        definition=FieldDefinition("Whether the node is a class or a property."),
        meaning=Omitted,
    )
    meta: Field[HpNodeMeta] = field(
        definition=FieldDefinition("The node's stated annotations."),
        meaning=Omitted,
    )