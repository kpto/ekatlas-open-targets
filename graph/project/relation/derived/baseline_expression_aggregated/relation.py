"""The union of the release's six aggregated expression intermediates.

Each intermediate is restated in the common column set by the
project_to_common_shape operation — the columns a source states pass
through, the columns it does not state become typed absences — and the six
restatements stack. The relation publishes the stack: its grain, its
declared identity composition and what the mirror cannot say about the
rows it states.
"""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.modules.project_to_common_shape import project_to_common_shape
from project.relation.source.baseline_expression_dice_celltype_rows import (
    BaselineExpressionDiceCelltypeRows,
)
from project.relation.source.baseline_expression_gtex_tissue_rows import (
    BaselineExpressionGtexTissueRows,
)
from project.relation.source.baseline_expression_pride_tissue_rows import (
    BaselineExpressionPrideTissueRows,
)
from project.relation.source.baseline_expression_tabula_sapiens_celltype_rows import (  # noqa: E501
    BaselineExpressionTabulaSapiensCelltypeRows,
)
from project.relation.source.baseline_expression_tabula_sapiens_tissue_celltype_rows import (  # noqa: E501
    BaselineExpressionTabulaSapiensTissueCelltypeRows,
)
from project.relation.source.baseline_expression_tabula_sapiens_tissue_rows import (  # noqa: E501
    BaselineExpressionTabulaSapiensTissueRows,
)

gtex_rows = BaselineExpressionGtexTissueRows.row_source().custom_op(
    project_to_common_shape,
    columns={
        "target_from_source_id": None,
        "target_id": "targetId",
        "datasource_id": "datasourceId",
        "datatype_id": "datatypeId",
        "unit": "unit",
        "tissue_biosample_id": "tissueBiosampleId",
        "tissue_biosample_from_source": "tissueBiosampleFromSource",
        "celltype_biosample_id": None,
        "celltype_biosample_from_source": None,
        "min": "min",
        "q1": "q1",
        "median": "median",
        "q3": "q3",
        "max": "max",
        "distribution_score": "distribution_score",
        "specificity_score": "specificity_score",
    },
)
pride_rows = BaselineExpressionPrideTissueRows.row_source().custom_op(
    project_to_common_shape,
    columns={
        "target_from_source_id": "targetFromSourceId",
        "target_id": "targetId",
        "datasource_id": "datasourceId",
        "datatype_id": "datatypeId",
        "unit": "unit",
        "tissue_biosample_id": "tissueBiosampleId",
        "tissue_biosample_from_source": "tissueBiosampleFromSource",
        "celltype_biosample_id": None,
        "celltype_biosample_from_source": None,
        "min": "min",
        "q1": "q1",
        "median": "median",
        "q3": "q3",
        "max": "max",
        "distribution_score": "distribution_score",
        "specificity_score": None,
    },
)
tabula_celltype_rows = (
    BaselineExpressionTabulaSapiensCelltypeRows.row_source().custom_op(
        project_to_common_shape,
        columns={
            "target_from_source_id": None,
            "target_id": "targetId",
            "datasource_id": "datasourceId",
            "datatype_id": "datatypeId",
            "unit": "unit",
            "tissue_biosample_id": "tissueBiosampleId",
            "tissue_biosample_from_source": "tissueBiosampleFromSource",
            "celltype_biosample_id": "celltypeBiosampleId",
            "celltype_biosample_from_source": "celltypeBiosampleFromSource",
            "min": "min",
            "q1": "q1",
            "median": "median",
            "q3": "q3",
            "max": "max",
            "distribution_score": "distribution_score",
            "specificity_score": "specificity_score",
        },
    )
)
tabula_tissue_rows = (
    BaselineExpressionTabulaSapiensTissueRows.row_source().custom_op(
        project_to_common_shape,
        columns={
            "target_from_source_id": None,
            "target_id": "targetId",
            "datasource_id": "datasourceId",
            "datatype_id": "datatypeId",
            "unit": "unit",
            "tissue_biosample_id": "tissueBiosampleId",
            "tissue_biosample_from_source": "tissueBiosampleFromSource",
            "celltype_biosample_id": "celltypeBiosampleId",
            "celltype_biosample_from_source": "celltypeBiosampleFromSource",
            "min": "min",
            "q1": "q1",
            "median": "median",
            "q3": "q3",
            "max": "max",
            "distribution_score": "distribution_score",
            "specificity_score": "specificity_score",
        },
    )
)
tabula_tissue_celltype_rows = (
    BaselineExpressionTabulaSapiensTissueCelltypeRows.row_source()
    .custom_op(
        project_to_common_shape,
        columns={
            "target_from_source_id": None,
            "target_id": "targetId",
            "datasource_id": "datasourceId",
            "datatype_id": "datatypeId",
            "unit": "unit",
            "tissue_biosample_id": "tissueBiosampleId",
            "tissue_biosample_from_source": "tissueBiosampleFromSource",
            "celltype_biosample_id": "celltypeBiosampleId",
            "celltype_biosample_from_source": "celltypeBiosampleFromSource",
            "min": "min",
            "q1": "q1",
            "median": "median",
            "q3": "q3",
            "max": "max",
            "distribution_score": "distribution_score",
            "specificity_score": "specificity_score",
        },
    )
)
dice_rows = BaselineExpressionDiceCelltypeRows.row_source().custom_op(
    project_to_common_shape,
    columns={
        "target_from_source_id": None,
        "target_id": "targetId",
        "datasource_id": "datasourceId",
        "datatype_id": "datatypeId",
        "unit": "unit",
        "tissue_biosample_id": None,
        "tissue_biosample_from_source": None,
        "celltype_biosample_id": "celltypeBiosampleId",
        "celltype_biosample_from_source": "celltypeBiosampleFromSource",
        "min": "min",
        "q1": "q1",
        "median": "median",
        "q3": "q3",
        "max": "max",
        "distribution_score": "distribution_score",
        "specificity_score": "specificity_score",
    },
)

union_rows = (
    gtex_rows
    .union(pride_rows)
    .union(tabula_celltype_rows)
    .union(tabula_tissue_rows)
    .union(tabula_tissue_celltype_rows)
    .union(dice_rows)
)

coalesce_stated: Operation[
    [Selection[Nullable[str]], Selection[str]],
    str,
] = Operation(DEFAULT_OPERATIONS["coalesce"])

concat_key: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class BaselineExpressionAggregated(DerivedRelation(union_rows)):
    options = DerivedRelationOptions(
        name="baseline_expression_aggregated",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per aggregated expression measurement one of "
                    "the six pinned intermediates states: a target's "
                    "expression distribution in one tissue or cell type, "
                    "stated by one datasource for one datatype and unit"
                ),
                identity=(
                    "target_id",
                    "datasource_id",
                    "datatype_id",
                    "unit",
                    "tissue_biosample_id",
                    "tissue_biosample_from_source",
                    "celltype_biosample_id",
                    "celltype_biosample_from_source",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's aggregated baseline-expression "
                    "corpus: every row the six pinned study aggregations "
                    "state — a target's expression distribution in one "
                    "tissue or cell type, per datasource, datatype and "
                    "unit — with the quantiles, distribution score and "
                    "specificity score each intermediate states them in.",
                    limitations=(
                        Limitation(
                            "The six intermediates arrive already "
                            "aggregated: the raw expression inputs, the "
                            "harmonisation rules and the quartile "
                            "aggregation that produced them are outside "
                            "this mirror. No quantile or score here can "
                            "be re-derived, and the distribution score's "
                            "computation threshold and the specificity "
                            "score's method are not restated by any "
                            "pinned asset."
                        ),
                        Limitation(
                            "The release additionally validates the stated "
                            "target and biosample identifiers and excludes "
                            "the rows that fail validation, resolves the "
                            "proteomics source accessions to Ensembl gene "
                            "identifiers, and adds curated parent "
                            "biosample identifiers and quality-control "
                            "flags; none of that is restated here. The "
                            "union states every row the intermediates "
                            "state — 83,628,728 rows against the "
                            "published reference dataset's 83,290,030."
                        ),
                        Limitation(
                            "The proteomics rows carry the source's own "
                            "protein accessions as their target "
                            "identifiers; no Ensembl resolution is "
                            "performed here, so those rows' target "
                            "identifiers live in a different identifier "
                            "space from the rest of the corpus."
                        ),
                        Limitation(
                            "The common shape's tissue and cell-type "
                            "columns are declared absences where a source "
                            "states none: the GTEx and PRIDE aggregations "
                            "state the tissue dimension only, the DICE "
                            "aggregation states the cell-type dimension "
                            "only, and the three tabula_sapiens "
                            "aggregations state cell type, tissue, or "
                            "both. A null dimension is the source's "
                            "scope, not a missing measurement. PRIDE "
                            "states no specificity score at all, and the "
                            "other sources state it on most but not all "
                            "rows."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one aggregated expression measurement "
                        "a source states; no two rows share the declared "
                        "composition — measured: 83,628,728 distinct "
                        "compositions over 83,628,728 rows."
                    ),
                    Claim(
                        "The six intermediates stack without "
                        "deduplication; each row keeps the identifiers, "
                        "labels and scores its source states."
                    ),
                    Claim(
                        "The source-label components separate rows sharing "
                        "one biosample identifier: measured, 58,988 GTEx "
                        "rows and 8,030 PRIDE rows share their stated "
                        "tissue identifier with a row stating a different "
                        "source label."
                    ),
                ),
            ),
        ),
    )

    expression_key = computed_field(
        union_rows.shape.target_id.apply(
            concat_key,
            value_expression("|"),
            union_rows.shape.datasource_id,
            value_expression("|"),
            union_rows.shape.datatype_id,
            value_expression("|"),
            union_rows.shape.unit,
            value_expression("|"),
            coalesce_stated(
                union_rows.shape.tissue_biosample_id,
                value_expression(""),
            ),
            value_expression("|"),
            coalesce_stated(
                union_rows.shape.tissue_biosample_from_source,
                value_expression(""),
            ),
            value_expression("|"),
            coalesce_stated(
                union_rows.shape.celltype_biosample_id,
                value_expression(""),
            ),
            value_expression("|"),
            coalesce_stated(
                union_rows.shape.celltype_biosample_from_source,
                value_expression(""),
            ),
        ),
        definition=FieldDefinition(
            "The declared identity composition: the target identifier, "
            "datasource label, datatype, unit, tissue identifier, tissue "
            "source label, cell-type identifier and cell-type source "
            "label joined by vertical bars, an absent component encoded "
            "as an empty segment. No stated component value contains a "
            "bar or is empty (measured), so the encoding is one-to-one "
            "over the pinned rows.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        union_rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The source's own target identifier where a source states "
            "one; absent for the five aggregations that state no such "
            "identifier.",
            null_meaning=(
                "The row's source states no source target identifier."
            ),
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        union_rows.shape.target_id,
        definition=FieldDefinition(
            "The target identifier the row's source states: an Ensembl "
            "gene identifier for every stated row but the proteomics "
            "aggregation, whose stated identifiers are the source's own "
            "protein accessions.",
            null_meaning=(
                "The row's source states no target identifier."
            ),
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        union_rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource label the row's source states for the row.",
            null_meaning=(
                "The row's source states no datasource label."
            ),
        ),
        meaning=Omitted,
    )
    datatype_id = computed_field(
        union_rows.shape.datatype_id,
        definition=FieldDefinition(
            "The datatype the row's source states for the row: 'bulk "
            "rna-seq', 'mass-spectrometry proteomics' or 'scrna-seq'.",
            null_meaning="The row's source states no datatype.",
        ),
        meaning=Omitted,
    )
    unit = computed_field(
        union_rows.shape.unit,
        definition=FieldDefinition(
            "The expression unit the row's source states for the row: "
            "'TPM', 'PPB (iBAQ)' or 'CPM(pseudobulk sum[counts])'.",
            null_meaning="The row's source states no expression unit.",
        ),
        meaning=Omitted,
    )
    tissue_biosample_id = computed_field(
        union_rows.shape.tissue_biosample_id,
        definition=FieldDefinition(
            "The tissue identifier the row's source states; absent for "
            "the cell-type-only aggregations.",
            null_meaning=(
                "The row's source states no tissue identifier; the "
                "measurement is scoped to a cell type, not a tissue."
            ),
        ),
        meaning=Omitted,
    )
    tissue_biosample_from_source = computed_field(
        union_rows.shape.tissue_biosample_from_source,
        definition=FieldDefinition(
            "The source's own tissue label for the row; absent for the "
            "cell-type-only aggregations. With the cell-type source "
            "label, it separates rows that share one stated biosample "
            "identifier.",
            null_meaning=(
                "The row's source states no source tissue label."
            ),
        ),
        meaning=Omitted,
    )
    celltype_biosample_id = computed_field(
        union_rows.shape.celltype_biosample_id,
        definition=FieldDefinition(
            "The cell-type identifier the row's source states; absent "
            "for the tissue-only aggregations.",
            null_meaning=(
                "The row's source states no cell-type identifier; the "
                "measurement is scoped to a tissue, not a cell type."
            ),
        ),
        meaning=Omitted,
    )
    celltype_biosample_from_source = computed_field(
        union_rows.shape.celltype_biosample_from_source,
        definition=FieldDefinition(
            "The source's own cell-type label for the row; absent for the "
            "tissue-only aggregations.",
            null_meaning=(
                "The row's source states no source cell-type label."
            ),
        ),
        meaning=Omitted,
    )
    min = computed_field(
        union_rows.shape.min,
        definition=FieldDefinition(
            "The minimum of the row's expression distribution, in the "
            "row's stated unit.",
            null_meaning=(
                "The row's source states no minimum for the distribution."
            ),
        ),
        meaning=Omitted,
    )
    q1 = computed_field(
        union_rows.shape.q1,
        definition=FieldDefinition(
            "The first quartile of the row's expression distribution, in "
            "the row's stated unit.",
            null_meaning=(
                "The row's source states no first quartile for the "
                "distribution."
            ),
        ),
        meaning=Omitted,
    )
    median = computed_field(
        union_rows.shape.median,
        definition=FieldDefinition(
            "The median of the row's expression distribution, in the row's "
            "stated unit.",
            null_meaning=(
                "The row's source states no median for the distribution."
            ),
        ),
        meaning=Omitted,
    )
    q3 = computed_field(
        union_rows.shape.q3,
        definition=FieldDefinition(
            "The third quartile of the row's expression distribution, in "
            "the row's stated unit.",
            null_meaning=(
                "The row's source states no third quartile for the "
                "distribution."
            ),
        ),
        meaning=Omitted,
    )
    max = computed_field(
        union_rows.shape.max,
        definition=FieldDefinition(
            "The maximum of the row's expression distribution, in the "
            "row's stated unit.",
            null_meaning=(
                "The row's source states no maximum for the distribution."
            ),
        ),
        meaning=Omitted,
    )
    distribution_score = computed_field(
        union_rows.shape.distribution_score,
        definition=FieldDefinition(
            "The distribution score the row's source states for the "
            "distribution, between 0 and 1; its computation lives "
            "upstream of the pinned intermediate.",
            null_meaning=(
                "The row's source states no distribution score."
            ),
        ),
        meaning=Omitted,
    )
    specificity_score = computed_field(
        union_rows.shape.specificity_score,
        definition=FieldDefinition(
            "The specificity score the row's source states for the "
            "distribution, between 0 and 1; its method lives upstream of "
            "the pinned intermediate.",
            null_meaning=(
                "The row's source states no specificity score."
            ),
        ),
        meaning=Omitted,
    )