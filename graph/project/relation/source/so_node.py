"""The nodes the pinned Sequence Ontology export states."""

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

from project.asset.so import So


class SoNode(SourceRelation[So]):
    options = SourceRelationOptions(
        name="so_node",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per node — class or property — the pinned "
                    "Sequence Ontology export states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Sequence Ontology's nodes exactly as the "
                    "pinned export declares them: the sequence-feature "
                    "namespace's raw material.",
                    limitations=(
                        Limitation(
                            "Node identifiers are full URLs; the CURIE a "
                            "consumer quotes is the last path segment, "
                            "which this relation does not restate.",
                        ),
                        Limitation(
                            "A label is optional: the export states some "
                            "nodes without one, and the silence is kept.",
                        ),
                        Limitation(
                            "The export's node metadata (definitions, "
                            "synonyms, obsolescence marks) and its "
                            "hierarchy edges back no relation here; the "
                            "slice reads the node's name and kind only.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The export states one row per node identifier; a "
                        "node is either a class (a term) or a property (a "
                        "relation).",
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition(
            value="The node's full URL identifier.",
            null_meaning=(
                "The export states no identifier for this node."
            ),
        ),
        meaning=Omitted,
    )
    lbl: Field[str] = field(
        definition=FieldDefinition(
            value="The node's label as the export states it.",
            null_meaning=(
                "The export states no label for this node."
            ),
        ),
        meaning=Omitted,
    )
    type: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The node's kind: whether the export states it as a class "
                "(a term) or a property (a relation)."
            ),
            null_meaning=(
                "The export states no kind for this node."
            ),
        ),
        meaning=Omitted,
    )