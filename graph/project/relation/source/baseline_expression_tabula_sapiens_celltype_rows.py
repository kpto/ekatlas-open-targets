"""The tabula_sapiens cell-type aggregate rows the pinned intermediate states.

One row is one target's aggregated cell-type expression distribution as the
tabula_sapiens cell-type intermediate states it; the intermediate states no
row identity, so this relation states no contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.baseline_expression_aggregated import (
    BaselineExpressionAggregated,
)


class BaselineExpressionTabulaSapiensCelltypeRows(
    SourceRelation[BaselineExpressionAggregated],
):
    options = SourceRelationOptions(
        name="baseline_expression_tabula_sapiens_celltype_rows",
        contract=Omitted,
    )

    target_id: Field[str] = field(
        name="targetId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the intermediate states for "
                "the row's target; every stated row carries an ENSG "
                "identifier (10,003,310 of 10,003,310 rows)."
            ),
            null_meaning=(
                "The intermediate states no target identifier for the row."
            ),
        ),
        meaning=Omitted,
    )
    celltype_biosample_id: Field[str] = field(
        name="celltypeBiosampleId",
        definition=FieldDefinition(
            value=(
                "The cell-type identifier the intermediate states for the "
                "row's cell type; every stated row carries one."
            ),
            null_meaning=(
                "The intermediate states no cell-type identifier for the "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    datasource_id: Field[str] = field(
        name="datasourceId",
        definition=FieldDefinition(
            value=(
                "The datasource label the intermediate states for the row; "
                "every stated row carries the same label 'tabula_sapiens'."
            ),
            null_meaning=(
                "The intermediate states no datasource label for the row."
            ),
        ),
        meaning=Omitted,
    )
    datatype_id: Field[str] = field(
        name="datatypeId",
        definition=FieldDefinition(
            value=(
                "The datatype the intermediate states for the row; every "
                "stated row carries the same datatype 'scrna-seq'."
            ),
            null_meaning=(
                "The intermediate states no datatype for the row."
            ),
        ),
        meaning=Omitted,
    )
    unit: Field[str] = field(
        name="unit",
        definition=FieldDefinition(
            value=(
                "The expression unit the intermediate states for the row; "
                "every stated row carries the same unit 'CPM(pseudobulk "
                "sum[counts])'."
            ),
            null_meaning=(
                "The intermediate states no expression unit for the row."
            ),
        ),
        meaning=Omitted,
    )
    tissue_biosample_id: Field[str] = field(
        name="tissueBiosampleId",
        definition=FieldDefinition(
            value=(
                "The tissue identifier column the intermediate carries for "
                "the row; every stated row leaves it absent."
            ),
            null_meaning=(
                "The intermediate states no tissue identifier for the row "
                "(every one of the 10,003,310 rows does)."
            ),
        ),
        meaning=Omitted,
    )
    tissue_biosample_from_source: Field[str] = field(
        name="tissueBiosampleFromSource",
        definition=FieldDefinition(
            value=(
                "The source's own tissue label column the intermediate "
                "carries for the row; every stated row leaves it absent."
            ),
            null_meaning=(
                "The intermediate states no source tissue label for the "
                "row (every one of the 10,003,310 rows does)."
            ),
        ),
        meaning=Omitted,
    )
    celltype_biosample_from_source: Field[str] = field(
        name="celltypeBiosampleFromSource",
        definition=FieldDefinition(
            value=(
                "The source's own cell-type label the intermediate states "
                "for the row."
            ),
            null_meaning=(
                "The intermediate states no source cell-type label for the "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    min: Field[float] = field(
        name="min",
        definition=FieldDefinition(
            value=(
                "The minimum the intermediate states for the row's "
                "expression distribution, in the row's stated unit; no "
                "stated value is negative."
            ),
            null_meaning=(
                "The intermediate states no minimum for the row."
            ),
        ),
        meaning=Omitted,
    )
    q1: Field[float] = field(
        name="q1",
        definition=FieldDefinition(
            value=(
                "The first quartile the intermediate states for the row's "
                "expression distribution, in the row's stated unit; no "
                "stated row violates the quartile ordering."
            ),
            null_meaning=(
                "The intermediate states no first quartile for the row."
            ),
        ),
        meaning=Omitted,
    )
    median: Field[float] = field(
        name="median",
        definition=FieldDefinition(
            value=(
                "The median the intermediate states for the row's "
                "expression distribution, in the row's stated unit."
            ),
            null_meaning=(
                "The intermediate states no median for the row."
            ),
        ),
        meaning=Omitted,
    )
    q3: Field[float] = field(
        name="q3",
        definition=FieldDefinition(
            value=(
                "The third quartile the intermediate states for the row's "
                "expression distribution, in the row's stated unit."
            ),
            null_meaning=(
                "The intermediate states no third quartile for the row."
            ),
        ),
        meaning=Omitted,
    )
    max: Field[float] = field(
        name="max",
        definition=FieldDefinition(
            value=(
                "The maximum the intermediate states for the row's "
                "expression distribution, in the row's stated unit."
            ),
            null_meaning=(
                "The intermediate states no maximum for the row."
            ),
        ),
        meaning=Omitted,
    )
    distribution_score: Field[float] = field(
        name="distribution_score",
        definition=FieldDefinition(
            value=(
                "The distribution score the intermediate states for the "
                "row, between 0 and 1; the computation that produced it "
                "lives upstream of the pinned intermediate and its "
                "threshold is not restated by the asset."
            ),
            null_meaning=(
                "The intermediate states no distribution score for the "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    specificity_score: Field[float] = field(
        name="specificity_score",
        definition=FieldDefinition(
            value=(
                "The specificity score the intermediate states for the "
                "row, between 0 and 1 on 7,332,780 of the 10,003,310 rows; "
                "the method that produced it lives upstream of the pinned "
                "intermediate."
            ),
            null_meaning=(
                "The intermediate states no specificity score for the row "
                "(2,670,530 of 10,003,310 rows)."
            ),
        ),
        meaning=Omitted,
    )