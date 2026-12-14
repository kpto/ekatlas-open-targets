"""The object cross-reference links the pinned Ensembl human core dump states."""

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


class EnsemblObjectXref(SourceRelation[EnsemblHumanCoreXrefs]):
    options = SourceRelationOptions(
        name="ensembl_object_xref",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per link the dump states between a dump "
                    "object and a cross-reference"
                ),
                identity=("object_xref_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the accession resolution its object links: every "
                    "link the pinned dump states between one of its objects "
                    "— a gene, a transcript or another object type — and "
                    "one of its cross-references.",
                    limitations=(
                        Limitation(
                            "The dump states links for every object type "
                            "it holds; scoping to the objects a resolution "
                            "reads is not the source's claim."
                        ),
                        Limitation(
                            "The object identifier is the dump's internal "
                            "one; only the stable identifier names an "
                            "object across sources."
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
                        "The dump states one row per object link; the "
                        "identifier is the dump's internal one."
                    ),
                ),
            ),
        ),
    )

    object_xref_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the object link.",
        ),
        meaning=Omitted,
    )
    ensembl_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the linked object.",
        ),
        meaning=Omitted,
    )
    ensembl_object_type: Field[str] = field(
        definition=FieldDefinition(
            "The object type the dump states for the linked object.",
        ),
        meaning=Omitted,
    )
    xref_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the linked "
            "cross-reference.",
        ),
        meaning=Omitted,
    )
    linkage_annotation: Field[str] = field(
        definition=FieldDefinition(
            "The linkage annotation the dump states for the link.",
            null_meaning="The dump states no linkage annotation for the "
                         "link.",
        ),
        meaning=Omitted,
    )
    analysis_id: Field[int] = field(
        definition=FieldDefinition(
            "The dump's internal identifier of the analysis that created "
            "the link.",
            null_meaning="The dump states no analysis for the link.",
        ),
        meaning=Omitted,
    )
