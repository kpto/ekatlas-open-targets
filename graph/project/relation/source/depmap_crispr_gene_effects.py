"""The DepMap CRISPR gene-effect cells the pinned matrix states."""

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

from project.asset.depmap_crispr_gene_effects import DepmapCrisprGeneEffects


class DepmapCrisprGeneEffects(SourceRelation[DepmapCrisprGeneEffects]):
    options = SourceRelationOptions(
        name="depmap_crispr_gene_effects",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per model-gene cell the pinned effect matrix "
                    "states"
                ),
                identity=("model_id", "gene_label"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the CRISPR gene-effect cells the pinned matrix "
                    "gives: for every model the matrix states, the effect "
                    "value it states for each gene column, as the file gives "
                    "it.",
                    limitations=(
                        Limitation(
                            "The gene is named only by the matrix's column "
                            "label, in the file's 'SYMBOL (entrez)' form: no "
                            "gene identifier is resolved here, and the "
                            "entrez part of the label is not read.",
                        ),
                        Limitation(
                            "An empty cell states no effect for the "
                            "model-gene pair: the effect is null, never a "
                            "zero, and the cell still appears as a row.",
                        ),
                        Limitation(
                            "The file states no threshold, direction policy "
                            "or dependency rule; what an effect value means "
                            "beyond the file's own numbers is outside this "
                            "relation.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one model-gene cell; no two rows share a "
                        "model identifier and gene label."
                    ),
                ),
            ),
        ),
    )

    model_id: Field[str] = field(
        name="model_id",
        definition=FieldDefinition(
            value=(
                "The DepMap model identifier the matrix row states, in the "
                "file's first column."
            ),
            null_meaning="The matrix row states no model identifier.",
        ),
        meaning=Omitted,
    )
    gene_label: Field[str] = field(
        name="gene_label",
        definition=FieldDefinition(
            value=(
                "The gene column label the matrix states, in the file's "
                "'SYMBOL (entrez)' form."
            ),
            null_meaning="The matrix column states no gene label.",
        ),
        meaning=Omitted,
    )
    gene_effect: Field[float] = field(
        name="gene_effect",
        definition=FieldDefinition(
            value=(
                "The gene-effect value the file states for the model-gene "
                "pair, in the file's own numbers."
            ),
            null_meaning=(
                "The file states no effect for this model-gene pair: the "
                "cell is empty."
            ),
        ),
        meaning=Omitted,
    )
