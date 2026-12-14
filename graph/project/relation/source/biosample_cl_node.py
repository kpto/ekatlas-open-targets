"""The terms the pinned Cell Ontology export states."""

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

from project.asset.biosample_ontologies import BiosampleOntologies


class BiosampleTermDefinition(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The definition text."),
        meaning=Omitted,
    )


class BiosampleXref(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The cross-reference value."),
        meaning=Omitted,
    )


class BiosampleSynonym(Struct):
    val: Field[str] = field(
        definition=FieldDefinition("The synonym text."),
        meaning=Omitted,
    )


class BiosampleNodeMeta(Struct):
    definition: Field[BiosampleTermDefinition] = field(
        definition=FieldDefinition(
            "The node's definition, when it states one.",
        ),
        meaning=Omitted,
    )
    xrefs: Field[Array[BiosampleXref]] = field(
        definition=FieldDefinition("The node's cross-references."),
        meaning=Omitted,
    )
    synonyms: Field[Array[BiosampleSynonym]] = field(
        definition=FieldDefinition(
            "The node's synonyms as the graph states them.",
        ),
        meaning=Omitted,
    )


class BiosampleClNode(SourceRelation[BiosampleOntologies]):
    options = SourceRelationOptions(
        name="biosample_cl_node",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per node the pinned Cell Ontology export "
                    "states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Cell Ontology terms exactly as the pinned "
                    "export declares them: the cell-type vocabulary one of "
                    "the three biosample graphs is merged from.",
                    limitations=(
                        Limitation(
                            "The export imports other ontologies: GO, "
                            "Uberon, taxonomy, protein and chemistry terms "
                            "stand among its nodes, and the export draws no "
                            "boundary the merge could read."
                        ),
                        Limitation(
                            "Node identifiers are URLs of several shapes; "
                            "the export restates no CURIE field."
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
                        "node is a class, a property or an individual as "
                        "the export types it."
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The node's URL identifier."),
        meaning=Omitted,
    )
    lbl: Field[str] = field(
        definition=FieldDefinition("The node's label as the graph states it."),
        meaning=Omitted,
    )
    meta: Field[BiosampleNodeMeta] = field(
        definition=FieldDefinition("The node's stated annotations."),
        meaning=Omitted,
    )