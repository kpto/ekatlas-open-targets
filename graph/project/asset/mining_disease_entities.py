"""The pinned mined disease-entity extraction of the release mirror."""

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


class MiningDiseaseEntities(Asset):

    options = AssetOptions(
        name="mining_disease_entities",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the mined disease-entity extraction pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every mined label text the pinned file extracts diseases "
                "from"
            ),
            authority=AssetAuthority.INFERRED,
            basis=(
                "the release's disease named-entity recognition model, "
                "staged in the input mirror for this release with the "
                "model revision it pinned"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report"
                / "mining_disease_entities"
                / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the disease-entity source relation the clinical "
                "family reads: the disease-name extractions the pinned "
                "file states for mined label texts, exactly as the file "
                "states them.",
                limitations=(
                    Limitation(
                        "Model output — disease named-entity recognition "
                        "at the pinned revision — not a curated vocabulary; "
                        "the extractions carry no validation this mirror "
                        "states."
                    ),
                    Limitation(
                        "The file states no study or report key: it "
                        "extracts diseases from label texts as text, and "
                        "the mining links the release builds from these "
                        "extractions are not re-derived here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per mined label text, keyed by the text the "
                    "file states; the file states 3,238 such rows."
                ),
            ),
        ),
    )
