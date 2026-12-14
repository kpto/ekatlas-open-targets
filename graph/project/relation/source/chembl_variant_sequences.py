"""The variant-sequence rows the pinned ChEMBL 37 archive states."""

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


class ChemblVariantSequences(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_variant_sequences",
        contract=Contract(
            definition=Definition(
                grain="one row per variant sequence ChEMBL 37 states",
                identity=("variant_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its variants: every variant "
                    "sequence the pinned ChEMBL 37 archive states, so the "
                    "mutation an assay targets can be named by the variant "
                    "description ChEMBL gives it.",
                    limitations=(
                        Limitation(
                            "The archive states the variant's accession, "
                            "version, isoform, sequence, organism and "
                            "taxonomy columns that back no relation here; "
                            "the slice reads the mutation description."
                        ),
                        Limitation(
                            "ChEMBL states 'UNDEFINED MUTATION' where it "
                            "names no specific mutation; the slice treats "
                            "that placeholder as the absence of a mutation, "
                            "not as a mutation named."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per variant sequence; "
                        "the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    variant_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the variant sequence.",
        ),
        meaning=Omitted,
    )
    mutation: Field[str] = field(
        definition=FieldDefinition(
            "The mutation description ChEMBL states for the variant, "
            "where it names one.",
            null_meaning="ChEMBL 37 states no mutation description.",
        ),
        meaning=Omitted,
    )
