"""Bind the aggregated-expression union rows to the baseline-expression record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.baseline_expression.node import BaselineExpressionNode
from project.relation.derived.baseline_expression_aggregated.relation import (
    BaselineExpressionAggregated,
)


baseline_expression_binding = node_binding(
    target=BaselineExpressionNode,
    rows=BaselineExpressionAggregated.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.expression_key.alter_rows().drop_null(),
        properties=BaselineExpressionNode(),
    ),
    name="baseline_expression_aggregated_measurements",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The baseline_expression_aggregated relation fulfils the "
                "baseline-expression use as the platform's record of "
                "aggregated expression: each row of the six-intermediates "
                "union supplies one record, keyed by the declared "
                "composition of target, datasource, datatype, unit, "
                "tissue, cell type and the two source labels, covering "
                "every row the pinned intermediates state — 83,628,728 "
                "records against the published reference dataset's "
                "83,290,030 rows.",
                limitations=(
                    Limitation(
                        "The record set is 338,698 rows larger than the "
                        "published reference dataset: the release's "
                        "identifier-validation exclusions, its "
                        "proteomics-accession resolution and its curated "
                        "parents and quality flags are not restated "
                        "here, so no record carries them and the "
                        "proteomics records' target identifiers are the "
                        "source accessions, not resolved Ensembl gene "
                        "identifiers."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One union row produces one baseline-expression "
                    "record.",
                ),
            ),
        ),
    ),
)