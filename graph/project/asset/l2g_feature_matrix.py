"""The pinned locus-to-gene feature matrix of the release mirror."""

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


class L2gFeatureMatrix(Asset):

    options = AssetOptions(
        name="l2g_feature_matrix",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the locus-to-gene feature matrix pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every (credible set, gene) candidate pair the pinned "
                "matrix states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's feature-matrix intermediate, "
                "fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate" / "l2g_feature_matrix"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the feature-matrix source relation: every "
                "(credible set, gene) candidate pair and every feature "
                "the pinned matrix states, exactly as the matrix states "
                "it.",
                limitations=(
                    Limitation(
                        "A feature-matrix intermediate built by the "
                        "release's feature step from the release's "
                        "published colocalisation, credible-set, "
                        "interaction, interval, study, target and variant "
                        "outputs; the matrix states what those datasets "
                        "yielded for each pair, not their rows.",
                    ),
                    Limitation(
                        "The matrix states features and flags, no verdict: "
                        "it carries no score, no threshold and no "
                        "explanation, and the trained model that scored "
                        "these pairs is a binary artifact this mirror "
                        "does not re-run.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states Parquet part files; the engine's "
                    "Parquet reader reads the directory as one table."
                ),
                Claim(
                    "One row per (credible set, gene) candidate pair; the "
                    "matrix states no two rows with one pair."
                ),
            ),
        ),
    )