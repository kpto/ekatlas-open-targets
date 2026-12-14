"""The bioactivity rows the pinned ChEMBL 37 archive states."""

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


class ChemblActivities(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_activities",
        contract=Contract(
            definition=Definition(
                grain="one row per bioactivity measurement ChEMBL 37 states",
                identity=("activity_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its activity rows: every "
                    "bioactivity the pinned ChEMBL 37 archive states, with "
                    "the measurement, comment, action and modality columns "
                    "the slice reads.",
                    limitations=(
                        Limitation(
                            "The archive states further columns per "
                            "activity — relation, units, validity "
                            "comments, source identifiers — that back no "
                            "relation here."
                        ),
                        Limitation(
                            "The archive is a snapshot of ChEMBL 37; it "
                            "does not state current ChEMBL content, and a "
                            "measurement ChEMBL 37 does not state is "
                            "outside the slice whatever later releases "
                            "hold."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per activity; the "
                        "identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    activity_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the measurement.",
        ),
        meaning=Omitted,
    )
    assay_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the assay the measurement belongs to.",
        ),
        meaning=Omitted,
    )
    doc_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the document the measurement is "
            "cited from.",
            null_meaning="ChEMBL 37 cites the measurement to no document.",
        ),
        meaning=Omitted,
    )
    molregno: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the tested molecule.",
        ),
        meaning=Omitted,
    )
    standard_type: Field[str] = field(
        definition=FieldDefinition(
            "The standardised measurement type ChEMBL assigns (e.g. "
            "'IC50').",
            null_meaning="ChEMBL 37 states no standardised type.",
        ),
        meaning=Omitted,
    )
    standard_value: Field[float] = field(
        definition=FieldDefinition(
            "The standardised measurement value, in the standard units "
            "ChEMBL states alongside it.",
            null_meaning="ChEMBL 37 states no standardised value.",
        ),
        meaning=Omitted,
    )
    standard_units: Field[str] = field(
        definition=FieldDefinition(
            "The units of the standardised value as ChEMBL states them.",
            null_meaning="ChEMBL 37 states no units for the value.",
        ),
        meaning=Omitted,
    )
    standard_text_value: Field[str] = field(
        definition=FieldDefinition(
            "The text value ChEMBL states where the measurement carries "
            "no numeric value.",
            null_meaning="ChEMBL 37 states no text value.",
        ),
        meaning=Omitted,
    )
    pchembl_value: Field[float] = field(
        definition=FieldDefinition(
            "ChEMBL's pChEMBL value for the measurement: the negative "
            "base-10 logarithm of the molar half-maximal response, "
            "comparable across measurement types.",
            null_meaning="ChEMBL 37 states no pChEMBL value for the "
                         "measurement.",
        ),
        meaning=Omitted,
    )
    activity_comment: Field[str] = field(
        definition=FieldDefinition(
            "The depositor's comment on the measurement, where one is "
            "recorded — the free text the depositor's verdict is read "
            "from.",
            null_meaning="No depositor comment is recorded.",
        ),
        meaning=Omitted,
    )
    action_type: Field[str] = field(
        definition=FieldDefinition(
            "The action type ChEMBL records on the activity.",
            null_meaning="ChEMBL 37 records no action type.",
        ),
        meaning=Omitted,
    )
    modality: Field[str] = field(
        definition=FieldDefinition(
            "The modality ChEMBL states for the measurement (e.g. "
            "'Targeted Protein Degradation').",
            null_meaning="ChEMBL 37 states no modality.",
        ),
        meaning=Omitted,
    )
    potential_duplicate: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's flag that the measurement duplicates another: 1 "
            "where ChEMBL marks it a potential duplicate.",
            null_meaning="ChEMBL 37 states no duplicate flag.",
        ),
        meaning=Omitted,
    )
