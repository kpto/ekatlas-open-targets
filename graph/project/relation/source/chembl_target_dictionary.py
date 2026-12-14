"""The target rows the pinned ChEMBL 37 archive states."""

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


class ChemblTargetDictionary(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_target_dictionary",
        contract=Contract(
            definition=Definition(
                grain="one row per target ChEMBL 37 states",
                identity=("tid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement and target-class slices their "
                    "target rows: every target the pinned ChEMBL 37 archive "
                    "states, with the internal identifier, accession, name, "
                    "type and taxonomy columns the slices read.",
                    limitations=(
                        Limitation(
                            "The archive states further columns per target "
                            "— organism, species-group flag — that back no "
                            "relation here."
                        ),
                        Limitation(
                            "A ChEMBL target is ChEMBL's own construct, "
                            "not a platform target: mapping it to a gene of "
                            "the platform's universe is the resolution the "
                            "measurement slice declares, not the archive's "
                            "claim."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per target; the "
                        "internal identifier is ChEMBL's own and the "
                        "accession is stated wherever ChEMBL gives one."
                    ),
                ),
            ),
        ),
    )

    tid: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the target.",
        ),
        meaning=Omitted,
    )
    chembl_id: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's target accession (e.g. 'CHEMBL3921').",
        ),
        meaning=Omitted,
    )
    pref_name: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's preferred name for the target.",
        ),
        meaning=Omitted,
    )
    target_type: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's target type (e.g. 'SINGLE PROTEIN', 'PROTEIN "
            "FAMILY').",
            null_meaning="ChEMBL 37 states no target type.",
        ),
        meaning=Omitted,
    )
    tax_id: Field[int] = field(
        definition=FieldDefinition(
            "The NCBI taxonomy identifier of the target's organism as "
            "ChEMBL states it.",
            null_meaning="ChEMBL 37 states no taxonomy identifier.",
        ),
        meaning=Omitted,
    )
