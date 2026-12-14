"""The release's aggregated baseline-expression intermediates."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)


class BaselineExpressionAggregated(Asset):

    options = AssetOptions(
        name="baseline_expression_aggregated",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the aggregated baseline-expression intermediates pinned "
                "for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every row of the release's six aggregated expression "
                "intermediates"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's aggregated expression "
                "intermediates, fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate" / "baseline_expression"
                / "aggregated"
            ),
            format="parquet",
            members={
                "baseline_expression_gtex_tissue_rows": (
                    "GTEx/tissue/parquet"
                ),
                "baseline_expression_pride_tissue_rows": (
                    "PRIDE/tissue/parquet"
                ),
                "baseline_expression_tabula_sapiens_celltype_rows": (
                    "tabula_sapiens/celltype/parquet"
                ),
                "baseline_expression_tabula_sapiens_tissue_rows": (
                    "tabula_sapiens/tissue/parquet"
                ),
                "baseline_expression_tabula_sapiens_tissue_celltype_rows": (
                    "tabula_sapiens/tissue_celltype/parquet"
                ),
                "baseline_expression_dice_celltype_rows": (
                    "DICE/celltype/parquet"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the six aggregated-expression source relations: every "
                "row each of the release's six intermediates states, "
                "exactly as each intermediate states it.",
                limitations=(
                    Limitation(
                        "The intermediates arrive already aggregated: the "
                        "raw expression inputs they were built from are "
                        "not part of this mirror, and the aggregation that "
                        "produced them is upstream of the pinned assets. "
                        "No quantile, score or source label stated here "
                        "can be re-derived from the mirror's inputs."
                    ),
                    Limitation(
                        "The six intermediates share no single schema: two "
                        "state the tissue dimension only, one states the "
                        "cell-type dimension only, three state tissue, "
                        "cell type or both, and the states of the "
                        "specificity score and of the source target "
                        "identifier differ between them. The common shape "
                        "the union stacks is declared, not stated by any "
                        "one intermediate."
                    ),
                    Limitation(
                        "A pinned snapshot of the release mirror; it does "
                        "not state current expression content."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each member is one Parquet directory of part files; "
                    "the engine's Parquet reader reads each directory as "
                    "one table."
                ),
                Claim(
                    "The six members together state 83,628,728 rows: GTEx "
                    "tissue 3,185,352; PRIDE tissue 542,022; "
                    "tabula_sapiens cell type 10,003,310, tissue 3,824,795 "
                    "and tissue-cell type 65,198,044; DICE cell type "
                    "875,205."
                ),
            ),
        ),
    )