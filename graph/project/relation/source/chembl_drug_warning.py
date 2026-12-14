"""The drug-warning rows the pinned ChEMBL 37 archive states."""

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


class ChemblDrugWarning(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_drug_warning",
        contract=Contract(
            definition=Definition(
                grain="one row per drug warning ChEMBL 37 states",
                identity=("warning_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the warning slice its warnings: every drug "
                    "warning ChEMBL 37 states — a black-box or withdrawal "
                    "warning curated by ChEMBL — with the toxicity class, "
                    "country, description, year and EFO mapping the slice "
                    "reads.",
                    limitations=(
                        Limitation(
                            "The archive states a record identifier per "
                            "warning that backs no relation here; the "
                            "slice reads the warning identifier and the "
                            "molecule it is stated for."
                        ),
                        Limitation(
                            "A warning is ChEMBL's curation of a "
                            "regulatory action; the slice carries it as "
                            "ChEMBL states it and re-derives no regulatory "
                            "decision."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per drug warning; the "
                        "identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    warning_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the warning.",
        ),
        meaning=Omitted,
    )
    molregno: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the molecule the warning is "
            "stated for.",
        ),
        meaning=Omitted,
    )
    warning_type: Field[str] = field(
        definition=FieldDefinition(
            "The type of warning ChEMBL states (e.g. 'Black Box Warning', "
            "'Withdrawn').",
        ),
        meaning=Omitted,
    )
    warning_class: Field[str] = field(
        definition=FieldDefinition(
            "The toxicity class ChEMBL assigns the warning (e.g. "
            "'hepatotoxicity').",
            null_meaning="ChEMBL 37 states no toxicity class.",
        ),
        meaning=Omitted,
    )
    warning_country: Field[str] = field(
        definition=FieldDefinition(
            "The country that issued the warning, as ChEMBL states it.",
        ),
        meaning=Omitted,
    )
    warning_description: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's description of the warning.",
            null_meaning="ChEMBL 37 states no warning description.",
        ),
        meaning=Omitted,
    )
    warning_year: Field[int] = field(
        definition=FieldDefinition(
            "The year the warning was issued, where ChEMBL states one.",
            null_meaning="ChEMBL 37 states no warning year.",
        ),
        meaning=Omitted,
    )
    efo_term: Field[str] = field(
        definition=FieldDefinition(
            "The EFO term label ChEMBL maps the warning to, where it "
            "states one.",
            null_meaning="ChEMBL 37 maps the warning to no EFO term.",
        ),
        meaning=Omitted,
    )
    efo_id: Field[str] = field(
        definition=FieldDefinition(
            "The EFO identifier ChEMBL maps the warning to, where it "
            "states one.",
            null_meaning="ChEMBL 37 maps the warning to no EFO identifier.",
        ),
        meaning=Omitted,
    )
    efo_id_for_warning_class: Field[str] = field(
        definition=FieldDefinition(
            "The EFO identifier ChEMBL maps the warning's class to, where "
            "it states one.",
            null_meaning=(
                "ChEMBL 37 maps the warning class to no EFO identifier."
            ),
        ),
        meaning=Omitted,
    )
