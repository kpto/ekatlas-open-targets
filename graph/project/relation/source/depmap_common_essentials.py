"""The gene labels the pinned DepMap common-essentials list states."""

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

from project.asset.depmap_common_essentials import DepmapCommonEssentials


class DepmapCommonEssentials(SourceRelation[DepmapCommonEssentials]):
    options = SourceRelationOptions(
        name="depmap_common_essentials",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene label the pinned common-essentials "
                    "list states"
                ),
                identity=("Essentials",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the gene labels the pinned common-essentials "
                    "list gives as common essentials, exactly as the file "
                    "lists them.",
                    limitations=(
                        Limitation(
                            "The list is the file's own curated set: no "
                            "derivation from effect values is stated in the "
                            "file, and none is performed here.",
                        ),
                        Limitation(
                            "The labels are in the effect matrix's "
                            "'SYMBOL (entrez)' form; no gene identifier is "
                            "resolved here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene label; no two rows share a "
                        "label."
                    ),
                ),
            ),
        ),
    )

    gene_label: Field[str] = field(
        name="Essentials",
        definition=FieldDefinition(
            value=(
                "The gene label the file lists as a common essential, in "
                "the effect matrix's 'SYMBOL (entrez)' form."
            ),
            null_meaning="The file states no gene label for this row.",
        ),
        meaning=Omitted,
    )
