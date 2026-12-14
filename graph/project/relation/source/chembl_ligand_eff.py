"""The ligand-efficiency rows the pinned ChEMBL 37 archive states."""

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


class ChemblLigandEff(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_ligand_eff",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per ligand-efficiency record ChEMBL 37 states "
                    "for an activity"
                ),
                identity=("activity_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its ligand-efficiency rows: "
                    "the ligand-efficiency and lipophilic-efficiency values "
                    "the pinned ChEMBL 37 archive states per activity.",
                    limitations=(
                        Limitation(
                            "The archive states further columns per record "
                            "— binding efficiency index and its standard "
                            "error — that back no relation here."
                        ),
                        Limitation(
                            "The values are ChEMBL's own computations from "
                            "the measurement; the slice carries them as the "
                            "archive states them and re-computes nothing."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per activity that "
                        "carries ligand-efficiency values; the identifier "
                        "is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    activity_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the activity the values belong to.",
        ),
        meaning=Omitted,
    )
    le: Field[float] = field(
        definition=FieldDefinition(
            "ChEMBL's ligand efficiency for the activity.",
            null_meaning="ChEMBL 37 states no ligand efficiency.",
        ),
        meaning=Omitted,
    )
    lle: Field[float] = field(
        definition=FieldDefinition(
            "ChEMBL's lipophilic ligand efficiency for the activity.",
            null_meaning="ChEMBL 37 states no lipophilic ligand efficiency.",
        ),
        meaning=Omitted,
    )
