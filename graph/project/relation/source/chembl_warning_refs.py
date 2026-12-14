"""The warning-reference rows the pinned ChEMBL 37 archive states."""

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


class ChemblWarningRefs(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_warning_refs",
        contract=Contract(
            definition=Definition(
                grain="one row per reference ChEMBL 37 states for a warning",
                identity=("warnref_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the warning slice its references: every reference "
                    "ChEMBL 37 states in support of a drug warning, so each "
                    "warning can carry the sources it cites.",
                    limitations=(
                        Limitation(
                            "The archive states one row per reference; a "
                            "warning with several references is stated as "
                            "several rows, and collecting them per warning "
                            "is the warning slice's declared step, not the "
                            "archive's grain."
                        ),
                        Limitation(
                            "A reference is ChEMBL's citation of a "
                            "regulatory source; the slice carries the "
                            "identifier, source and URL as ChEMBL states "
                            "them and re-resolves nothing."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per warning reference; "
                        "the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    warnref_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the warning reference.",
        ),
        meaning=Omitted,
    )
    warning_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the warning the reference supports.",
        ),
        meaning=Omitted,
    )
    ref_type: Field[str] = field(
        definition=FieldDefinition(
            "The source ChEMBL states for the reference (e.g. 'DailyMed', "
            "'FDA').",
            null_meaning="ChEMBL 37 states no source for the reference.",
        ),
        meaning=Omitted,
    )
    ref_id: Field[str] = field(
        definition=FieldDefinition(
            "The identifier ChEMBL states for the reference in its source.",
            null_meaning="ChEMBL 37 states no identifier for the reference.",
        ),
        meaning=Omitted,
    )
    ref_url: Field[str] = field(
        definition=FieldDefinition(
            "The web address ChEMBL states for the reference.",
            null_meaning="ChEMBL 37 states no URL for the reference.",
        ),
        meaning=Omitted,
    )
