"""The external databases the pinned Ensembl human core dump names."""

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

from project.asset.ensembl_human_core_xrefs import EnsemblHumanCoreXrefs


class EnsemblExternalDb(SourceRelation[EnsemblHumanCoreXrefs]):
    options = SourceRelationOptions(
        name="ensembl_external_db",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per external database the Ensembl human core "
                    "dump names"
                ),
                identity=("external_db_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the accession resolution its database names: "
                    "every external database the pinned dump states, so a "
                    "consumer can tell which cross-references name a "
                    "UniProt accession from those naming anything else.",
                    limitations=(
                        Limitation(
                            "The dump states every external database it "
                            "knows, including deprecated and predicted "
                            "ones; scoping to the databases a resolution "
                            "reads is not the source's claim."
                        ),
                        Limitation(
                            "Columns are positional in the dump's table "
                            "order; the decoder assigns the declared names "
                            "by position, and the dump's null is "
                            "backslash-N."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The dump states one row per external database; "
                        "the identifier is the dump's internal one."
                    ),
                ),
            ),
        ),
    )

    external_db_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the external database.",
        ),
        meaning=Omitted,
    )
    db_name: Field[str] = field(
        definition=FieldDefinition(
            "The database's name as Ensembl states it.",
        ),
        meaning=Omitted,
    )
    db_release: Field[str] = field(
        definition=FieldDefinition(
            "The release of the external database the dump consulted.",
            null_meaning="The dump states no release for the database.",
        ),
        meaning=Omitted,
    )
    status: Field[str] = field(
        definition=FieldDefinition(
            "The confidence status Ensembl assigns the database.",
        ),
        meaning=Omitted,
    )
    priority: Field[int] = field(
        definition=FieldDefinition(
            "The priority Ensembl assigns the database.",
        ),
        meaning=Omitted,
    )
    db_display_name: Field[str] = field(
        definition=FieldDefinition(
            "The database's display name as Ensembl states it.",
            null_meaning="The dump states no display name for the database.",
        ),
        meaning=Omitted,
    )
    type: Field[str] = field(
        definition=FieldDefinition(
            "The kind of database Ensembl classifies it as.",
        ),
        meaning=Omitted,
    )
    secondary_db_name: Field[str] = field(
        definition=FieldDefinition(
            "The secondary database name the dump states, where it states one.",
            null_meaning="The dump states no secondary database name.",
        ),
        meaning=Omitted,
    )
    secondary_db_table: Field[str] = field(
        definition=FieldDefinition(
            "The secondary database table the dump states, where it states one.",
            null_meaning="The dump states no secondary database table.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition(
            "The database's description as the dump states it.",
            null_meaning="The dump states no description for the database.",
        ),
        meaning=Omitted,
    )
