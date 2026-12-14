"""The cross-references the pinned Ensembl human core dump states."""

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


class EnsemblXref(SourceRelation[EnsemblHumanCoreXrefs]):
    options = SourceRelationOptions(
        name="ensembl_xref",
        contract=Contract(
            definition=Definition(
                grain="one row per cross-reference the dump states",
                identity=("xref_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the accession resolution its accessions: every "
                    "cross-reference the pinned dump states, each naming "
                    "the external database it belongs to and the primary "
                    "identifier it states in that database.",
                    limitations=(
                        Limitation(
                            "The dump states every cross-reference it "
                            "holds, for genes, transcripts and other "
                            "objects alike; scoping to the objects a "
                            "resolution reads is not the source's claim."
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
                        "The dump states one row per cross-reference; the "
                        "identifier is the dump's internal one."
                    ),
                ),
            ),
        ),
    )

    xref_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the cross-reference.",
        ),
        meaning=Omitted,
    )
    external_db_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the external database the "
            "cross-reference belongs to.",
        ),
        meaning=Omitted,
    )
    dbprimary_acc: Field[str] = field(
        definition=FieldDefinition(
            "The primary identifier the cross-reference states in its "
            "external database.",
        ),
        meaning=Omitted,
    )
    display_label: Field[str] = field(
        definition=FieldDefinition(
            "The display label the dump gives the cross-reference.",
        ),
        meaning=Omitted,
    )
    version: Field[str] = field(
        definition=FieldDefinition(
            "The version the cross-reference states in its external "
            "database.",
            null_meaning="The cross-reference states no version.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition(
            "The description the dump gives the cross-reference.",
            null_meaning="The dump states no description for the "
                         "cross-reference.",
        ),
        meaning=Omitted,
    )
    info_type: Field[str] = field(
        definition=FieldDefinition(
            "The information type Ensembl assigns the cross-reference.",
        ),
        meaning=Omitted,
    )
    info_text: Field[str] = field(
        definition=FieldDefinition(
            "The information text the dump gives the cross-reference.",
        ),
        meaning=Omitted,
    )
