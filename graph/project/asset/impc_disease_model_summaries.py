"""The pinned IMPC disease-model summary file of the release mirror."""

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


class ImpcDiseaseModelSummaries(Asset):

    options = AssetOptions(
        name="impc_disease_model_summaries",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the IMPC disease-model summary file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every mouse-model disease-similarity statement the pinned "
                "file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the IMPC disease-model summary file fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "impc" / "disease_model_summary.csv"
            ),
            format="csv",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the IMPC disease-model summary source relation: every "
                "model-disease similarity statement the pinned file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the IMPC file; it does not "
                        "state current IMPC content."
                    ),
                    Limitation(
                        "The file states similarity scores on its own 0–100 "
                        "scale; it states no threshold, ranking or "
                        "calibration for them."
                    ),
                    Limitation(
                        "The IMPC directory's MGI report files — the model "
                        "coordinates and the phenotype references — are not "
                        "decodable by the engine's shipped readers; they "
                        "back no relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is comma-separated with a header row: one row "
                    "per model, marker and disease statement; the engine's "
                    "CSV reader decodes it."
                ),
            ),
        ),
    )