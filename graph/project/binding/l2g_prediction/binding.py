"""Bind the pinned feature matrix's candidate pairs to the l2g record."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Nullable,
    Purpose,
    node_binding,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.graph.l2g_prediction.node import L2GPredictionNode
from project.relation.source.l2g_feature_matrix import L2gFeatureMatrixRows

pair_key: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


l2g_prediction_binding = node_binding(
    target=L2GPredictionNode,
    rows=L2gFeatureMatrixRows.row_source(),
    bind=lambda row: NodeValues(
        build_key=pair_key(
            row.credible_set_id,
            value_expression("::"),
            row.gene_id,
        ).alter_rows().drop_null(),
        properties=L2GPredictionNode(),
    ),
    name="l2g_feature_matrix_candidates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The l2g_feature_matrix_rows relation fulfils the "
                "locus-to-gene use as the platform's candidate side: each "
                "pair the pinned feature matrix states supplies one "
                "record, keyed by the credible set's own identifier and "
                "the gene's Ensembl identifier joined by double colons, "
                "covering all 61,590,763 pairs the matrix states — "
                "1,527,080 GWAS credible sets over 77,437 genes, "
                "20,756,982 of them flagged protein-coding; the matrix "
                "states no pair without either identifier and no pair "
                "twice, and a pair stated without either would supply no "
                "record. The published dataset keeps 3,897,376 "
                "protein-coding pairs at or above the release's 0.05 "
                "threshold, and the score, the SHAP interpretation and "
                "the cut itself are model outputs this binding does not "
                "re-derive.",
                limitations=(
                    Limitation(
                        "The binding supplies 61,590,763 candidate "
                        "records where the published reference carries "
                        "3,897,376 scored rows: the 20,756,982 "
                        "protein-coding candidates the published cut "
                        "removes carry no score here either, and the "
                        "40,833,781 other-gene candidates sit outside "
                        "the published dataset's universe entirely.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One stated candidate pair produces one record.",
                ),
            ),
        ),
    ),
)