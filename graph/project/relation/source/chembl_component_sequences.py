"""The component-sequence rows the pinned ChEMBL 37 archive states."""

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


class ChemblComponentSequences(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_component_sequences",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per component sequence ChEMBL 37 states"
                ),
                identity=("component_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement and target-class slices their "
                    "accessions: every component sequence the pinned "
                    "ChEMBL 37 archive states, so a component can be named "
                    "by the UniProt accession ChEMBL gives it.",
                    limitations=(
                        Limitation(
                            "The archive states the full sequence, its "
                            "checksum, description, taxonomy and source "
                            "columns that back no relation here; the slice "
                            "reads the accession and nothing of the "
                            "sequence itself."
                        ),
                        Limitation(
                            "ChEMBL states the accession it assigns; a "
                            "component ChEMBL gives no accession carries "
                            "none, and no accession is inferred here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per component "
                        "sequence; the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    component_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the component sequence.",
        ),
        meaning=Omitted,
    )
    accession: Field[str] = field(
        definition=FieldDefinition(
            "The UniProt accession ChEMBL states for the component, where "
            "it states one.",
            null_meaning="ChEMBL 37 states no accession for the component.",
        ),
        meaning=Omitted,
    )
