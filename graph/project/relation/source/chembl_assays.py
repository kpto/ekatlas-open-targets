"""The assay rows the pinned ChEMBL 37 archive states."""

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


class ChemblAssays(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_assays",
        contract=Contract(
            definition=Definition(
                grain="one row per assay ChEMBL 37 states",
                identity=("assay_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its assay rows: every "
                    "assay the pinned ChEMBL 37 archive states, with the "
                    "identifier, type, description, organism, confidence, "
                    "target and variant columns the slice reads.",
                    limitations=(
                        Limitation(
                            "The archive states further columns per assay "
                            "— test type, category, strain, tissue, cell "
                            "type, source identifiers — that back no "
                            "relation here."
                        ),
                        Limitation(
                            "The assay's confidence score is ChEMBL's own "
                            "curation confidence, not a measure of the "
                            "measurement's quality; the slice carries it "
                            "as the archive states it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per assay; the "
                        "identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    assay_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the assay.",
        ),
        meaning=Omitted,
    )
    chembl_id: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's assay accession (e.g. 'CHEMBL872937').",
        ),
        meaning=Omitted,
    )
    assay_type: Field[str] = field(
        definition=FieldDefinition(
            "The assay type ChEMBL assigns (e.g. 'B' for binding).",
            null_meaning="ChEMBL 37 states no assay type.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition(
            "The description of the assay ChEMBL states.",
            null_meaning="ChEMBL 37 states no description.",
        ),
        meaning=Omitted,
    )
    assay_organism: Field[str] = field(
        definition=FieldDefinition(
            "The organism the assay was run in, as ChEMBL states it.",
            null_meaning="ChEMBL 37 states no assay organism.",
        ),
        meaning=Omitted,
    )
    confidence_score: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's curation confidence score for the assay.",
            null_meaning="ChEMBL 37 states no confidence score.",
        ),
        meaning=Omitted,
    )
    tid: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the target the assay measures "
            "against.",
            null_meaning="ChEMBL 37 states no target for the assay.",
        ),
        meaning=Omitted,
    )
    variant_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the variant sequence the "
            "assay targets, where one is stated.",
            null_meaning="ChEMBL 37 states no variant for the assay.",
        ),
        meaning=Omitted,
    )
