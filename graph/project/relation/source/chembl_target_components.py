"""The target-component links the pinned ChEMBL 37 archive states."""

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


class ChemblTargetComponents(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_target_components",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per link ChEMBL 37 states between a target "
                    "and one of its components"
                ),
                identity=("targcomp_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement and target-class slices their "
                    "component links: every link the pinned ChEMBL 37 "
                    "archive states between a target and one of its "
                    "components, so a target's components can be resolved "
                    "to accessions and classes.",
                    limitations=(
                        Limitation(
                            "The archive states a homologue flag per link "
                            "that back no relation here; the slice reads "
                            "the link and nothing about its provenance."
                        ),
                        Limitation(
                            "A link asserts that ChEMBL groups the "
                            "component under the target; it asserts no "
                            "binding, stoichiometry or mechanism."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per target-component "
                        "link; the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    targcomp_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the target-component link.",
        ),
        meaning=Omitted,
    )
    tid: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the target.",
        ),
        meaning=Omitted,
    )
    component_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the component.",
        ),
        meaning=Omitted,
    )
