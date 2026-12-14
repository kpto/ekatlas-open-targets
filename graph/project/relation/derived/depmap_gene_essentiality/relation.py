"""The gene-level DepMap essentiality the platform declares."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.depmap_gene_essentiality._stage import (
    ResolvedGeneSummaries,
)
from project.relation.source.depmap_common_essentials import (
    DepmapCommonEssentials,
)

essentiality_rows = ResolvedGeneSummaries.row_source().join(
    DepmapCommonEssentials.row_source(),
    on=lambda resolved, essentials: (
        resolved.gene_label,
        essentials.gene_label.alter_rows().drop_null(),
    ),
    how="left",
)


class DepmapGeneEssentiality(DerivedRelation(essentiality_rows)):
    options = DerivedRelationOptions(
        name="depmap_gene_essentiality",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene label the pinned DepMap effect matrix "
                    "states"
                ),
                identity=("gene_label",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's gene-level DepMap essentiality: "
                    "for every gene label the pinned effect matrix states, "
                    "the number of models the file states an effect for, the "
                    "most negative effect the file states for it, whether "
                    "the label sits on the pinned common-essentials list, "
                    "and the gene the label resolves to within the "
                    "platform's gene universe.",
                    limitations=(
                        Limitation(
                            "The matrix states no gene identifier: the gene "
                            "is the label's symbol resolved through the "
                            "platform's symbol resolution. 13 of the file's "
                            "18,434 labels resolve to nothing; they carry "
                            "no gene identity here.",
                        ),
                        Limitation(
                            "The essentials list is the file's own curated "
                            "set: membership is stated as the list gives it "
                            "and is not derived from effect values.",
                        ),
                        Limitation(
                            "The published release reads effect values "
                            "below -1 as dependencies; that threshold is the "
                            "release's policy, not the file's, and no "
                            "threshold is applied here.",
                        ),
                        Limitation(
                            "The file's model metadata, expression and "
                            "mutation matrices are outside this relation; "
                            "the per-tissue screen nesting the release shows "
                            "needs them and no relation here reads them.",
                        ),
                        Limitation(
                            "The count states models with a stated effect: "
                            "empty cells are not readings and never count.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene label the matrix states; no "
                        "two rows share a label."
                    ),
                    Claim(
                        "Every gene label carries at least one stated "
                        "effect: the most negative effect is present on "
                        "every row."
                    ),
                    Claim(
                        "is_essential is true exactly where the label "
                        "appears on the pinned common-essentials list, and "
                        "false where it does not."
                    ),
                ),
            ),
        ),
    )

    gene_label = computed_field(
        essentiality_rows.shape.left.extract(
            lambda resolved: resolved.gene_label,
        ),
        definition=FieldDefinition(
            "The gene label the matrix states, in the file's "
            "'SYMBOL (entrez)' form.",
        ),
        meaning=Omitted,
    )
    models_stated = computed_field(
        essentiality_rows.shape.left.extract(
            lambda resolved: resolved.models_stated,
        ),
        definition=FieldDefinition(
            "The number of models the file states a non-empty effect for "
            "under this label.",
        ),
        meaning=Omitted,
    )
    most_negative_effect = computed_field(
        essentiality_rows.shape.left.extract(
            lambda resolved: resolved.most_negative_effect,
        ),
        definition=FieldDefinition(
            "The most negative gene-effect value the file states for the "
            "label across the models.",
        ),
        meaning=Omitted,
    )
    is_essential = computed_field(
        essentiality_rows.shape.right.extract(
            lambda essentials: essentials.gene_label,
        ).default_to("__absent__").equals("__absent__").not_(),
        definition=FieldDefinition(
            "Whether the label appears on the pinned common-essentials "
            "list.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        essentiality_rows.shape.left.extract(
            lambda resolved: resolved.gene_symbol,
        ),
        definition=FieldDefinition(
            "The gene symbol the platform's resolution states for the "
            "label, where the label resolves.",
        ),
        meaning=Omitted,
    )
    ensembl_gene_id = computed_field(
        essentiality_rows.shape.left.extract(
            lambda resolved: resolved.ensembl_gene_id,
        ),
        definition=FieldDefinition(
            "The Ensembl gene identifier the platform's resolution states "
            "for the label, where the label resolves.",
        ),
        meaning=Omitted,
    )
