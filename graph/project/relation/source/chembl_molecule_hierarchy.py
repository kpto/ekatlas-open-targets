"""The molecule-hierarchy rows the pinned ChEMBL 37 archive states."""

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


class ChemblMoleculeHierarchy(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_molecule_hierarchy",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per molecule ChEMBL 37 states in the "
                    "molecule hierarchy"
                ),
                identity=("molregno",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the warning slice its parent molecules: every "
                    "molecule the pinned ChEMBL 37 archive places in the "
                    "hierarchy, so a warning stated for a salt or child "
                    "molecule can also be read under its parent drug.",
                    limitations=(
                        Limitation(
                            "The archive states an active-molecule column "
                            "per row that backs no relation here; the slice "
                            "reads the molecule and its parent."
                        ),
                        Limitation(
                            "A molecule stated as its own parent, or one "
                            "the hierarchy places no parent for, carries "
                            "no distinct parent; the slice re-derives no "
                            "hierarchy beyond the row it is given."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per molecule in the "
                        "hierarchy; the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    molregno: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the molecule.",
        ),
        meaning=Omitted,
    )
    parent_molregno: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the molecule's parent, where "
            "the hierarchy states one.",
            null_meaning="The hierarchy states no parent for the molecule.",
        ),
        meaning=Omitted,
    )
