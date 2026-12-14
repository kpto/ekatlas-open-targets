"""The component-class links the pinned ChEMBL 37 archive states."""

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

from project.asset.chembl_postgresql_dump import ChemblPostgresqlDump


class ChemblComponentClass(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_component_class",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per link ChEMBL 37 states between a component "
                    "and one of its protein classes"
                ),
                identity=("comp_class_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the target-class slice its class memberships: "
                    "every link the pinned ChEMBL 37 archive states between "
                    "a component and one of its protein classes, so the "
                    "genes a class groups can be collected from the "
                    "components it names.",
                    limitations=(
                        Limitation(
                            "A component can be linked to more than one "
                            "class; the slice states every membership the "
                            "archive gives and re-classifies nothing."
                        ),
                        Limitation(
                            "A link asserts that ChEMBL places the "
                            "component in the class; it asserts no "
                            "sequence-similarity threshold behind the "
                            "placement."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per component-class "
                        "link; the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    comp_class_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the component-class link.",
        ),
        meaning=Omitted,
    )
    component_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the component.",
        ),
        meaning=Omitted,
    )
    protein_class_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the protein class.",
        ),
        meaning=Omitted,
    )
