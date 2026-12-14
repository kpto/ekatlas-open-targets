"""The terms the pinned Uberon export states."""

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
from project.relation.source.biosample_cl_node import BiosampleNodeMeta


class BiosampleUberonNode(SourceRelation[BiosampleOntologies]):
    options = SourceRelationOptions(
        name="biosample_uberon_node",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per node the pinned Uberon export states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Uberon anatomy terms exactly as the pinned "
                    "export declares them: the tissue and anatomical-structure "
                    "vocabulary one of the three biosample graphs is merged "
                    "from.",
                    limitations=(
                        Limitation(
                            "The export imports other ontologies: GO, CL, "
                            "taxonomy, protein and chemistry terms stand "
                            "among its nodes, and the export draws no "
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