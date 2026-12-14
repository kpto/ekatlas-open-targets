"""The molecule rows the pinned ChEMBL 37 archive states."""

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


class ChemblMoleculeDictionary(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_molecule_dictionary",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule ChEMBL 37 states",
                identity=("molregno",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the warning and measurement slices their molecule "
                    "accessions: every molecule the pinned ChEMBL 37 archive "
                    "states, so an internal molecule identifier can be named "
                    "by the CHEMBL accession ChEMBL gives it.",
                    limitations=(
                        Limitation(
                            "The archive states the molecule's structure, "
                            "classification, approval and flag columns that "
                            "back no relation here; the slice reads the "
                            "internal identifier and the accession."
                        ),
                        Limitation(
                            "The drug slice's molecule rows come from the "
                            "pinned chembl_molecule intermediate, not this "
                            "archive; this relation names the accessions the "
                            "warning and measurement slices join on."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per molecule; the "
                        "internal identifier is ChEMBL's own and the "
                        "accession is stated wherever ChEMBL gives one."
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
    chembl_id: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's molecule accession (e.g. 'CHEMBL324340').",
        ),
        meaning=Omitted,
    )
