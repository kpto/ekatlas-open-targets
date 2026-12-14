"""The terms and properties the pinned EFO-OTAR-slim graph states."""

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

from project.asset.efo_otar_slim import EfoOtarSlim


class BasicPropertyValue(Struct):
    pred: Field[str] = field(
        definition=FieldDefinition("The predicate URI."),
        meaning=Omitted,
    )
    val: Field[str] = field(
        definition=FieldDefinition("The stated value."),
        meaning=Omitted,
    )


class TermDefinition(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The definition text."),
        meaning=Omitted,
    )
    xrefs: Field[Array[str]] = field(
        definition=FieldDefinition("The definition's cross-references."),
        meaning=Omitted,
    )


class Synonym(Struct):
    pred: Field[str] = field(
        definition=FieldDefinition(
            "The synonym predicate, e.g. hasExactSynonym.",
        ),
        meaning=Omitted,
    )
    synonymType: Field[str] = field(
        definition=FieldDefinition("The synonym's type tag."),
        meaning=Omitted,
    )
    val: Field[str] = field(
        definition=FieldDefinition("The synonym text."),
        meaning=Omitted,
    )
    xrefs: Field[Array[str]] = field(
        definition=FieldDefinition("The synonym's cross-references."),
        meaning=Omitted,
    )


class Xref(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The cross-reference value."),
        meaning=Omitted,
    )


class NodeMeta(Struct):
    basicPropertyValues: Field[Array[BasicPropertyValue]] = field(
        definition=FieldDefinition(
            "The term's basic property values, predicates and values as URIs.",
        ),
        meaning=Omitted,
    )
    comments: Field[Array[str]] = field(
        definition=FieldDefinition("The term's comments."),
        meaning=Omitted,
    )
    definition: Field[TermDefinition] = field(
        definition=FieldDefinition("The term's definition, when it states one."),
        meaning=Omitted,
    )
    deprecated: Field[bool] = field(
        definition=FieldDefinition(
            "Whether the source ontology obsoleted the term.",
        ),
        meaning=Omitted,
    )
    subsets: Field[Array[str]] = field(
        definition=FieldDefinition("The subsets the term belongs to."),
        meaning=Omitted,
    )
    synonyms: Field[Array[Synonym]] = field(
        definition=FieldDefinition("The term's synonyms as the graph states them."),
        meaning=Omitted,
    )
    xrefs: Field[Array[Xref]] = field(
        definition=FieldDefinition("The term's cross-references."),
        meaning=Omitted,
    )


class EfoNode(SourceRelation[EfoOtarSlim]):
    options = SourceRelationOptions(
        name="efo_node",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per node — class or property — the pinned slim "
                    "graph states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the terms, properties and their annotations exactly "
                    "as the pinned EFO-OTAR-slim graph declares them: the "
                    "disease and phenotype namespace's raw material.",
                    limitations=(
                        Limitation(
                            "Node identifiers are full URLs; the CURIE a "
                            "consumer quotes is the last path segment, which "
                            "the graph does not restate as a field."
                        ),
                        Limitation(
                            "The meta members are optional per node; an absent "
                            "member is the source's silence, filled here by "
                            "nothing."
                        ),
                        Limitation(
                            "The decoder reads the document's first graph; "
                            "the snapshot states exactly one."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The graph states one row per node identifier; a node "
                        "is either a class (a term) or a property (a "
                        "relation).",
                    ),
                    Claim(
                        "A term the source ontology obsoleted states its "
                        "obsolescence in its own meta; the graph does not "
                        "restate it elsewhere.",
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
    meta: Field[NodeMeta] = field(
        definition=FieldDefinition("The node's stated annotations."),
        meaning=Omitted,
    )