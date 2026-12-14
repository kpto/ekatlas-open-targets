"""The gene-summary join mechanics: matrix labels summarized per gene and
resolved against the platform's identities, flat under one meaning."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.modules.depmap_gene_effect_summary import (
    depmap_gene_effect_summary,
)
from project.relation.derived.gene_symbol_resolution.relation import (
    GeneSymbolResolution,
)
from project.relation.source.depmap_crispr_gene_effects import (
    DepmapCrisprGeneEffects,
)

summary_rows = DepmapCrisprGeneEffects.row_source().custom_op(
    depmap_gene_effect_summary,
)

resolved_rows = summary_rows.join(
    GeneSymbolResolution.row_source(),
    on=lambda summary, resolution: (
        summary.gene_label.before_separator(" ("),
        resolution.symbol,
    ),
    how="left",
)


class ResolvedGeneSummaries(Stage(resolved_rows)):
    options = StageOptions(
        name="resolved_gene_summaries",
        definition=Definition(
            grain=(
                "one row per gene label the pinned DepMap effect matrix "
                "states, with the gene the platform's resolution names for "
                "it"
            ),
            identity=("gene_label",),
        ),
    )

    gene_label = computed_field(
        resolved_rows.shape.left.extract(lambda summary: summary.gene_label),
        meaning=Omitted,
    )
    models_stated = computed_field(
        resolved_rows.shape.left.extract(
            lambda summary: summary.models_stated,
        ),
        meaning=Omitted,
    )
    most_negative_effect = computed_field(
        resolved_rows.shape.left.extract(
            lambda summary: summary.most_negative_effect,
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        resolved_rows.shape.right.extract(
            lambda resolution: resolution.symbol,
        ),
        meaning=Omitted,
    )
    ensembl_gene_id = computed_field(
        resolved_rows.shape.right.extract(
            lambda resolution: resolution.ensembl_gene_id,
        ),
        meaning=Omitted,
    )
