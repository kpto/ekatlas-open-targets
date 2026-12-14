"""The pinned mined drug-entity extraction of the release mirror."""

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


class MiningDrugEntities(Asset):

    options = AssetOptions(
        name="mining_drug_entities",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the mined drug-entity extraction pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every mined label text the pinned file extracts drugs from"
            ),
            authority=AssetAuthority.INFERRED,
            basis=(
                "the release's chemical-name extraction models, staged in "
                "the input mirror for this release with the model "
                "revisions they pinned"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report"
                / "mining_drug_entities"
                / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the drug-entity source relation the clinical family "
                "reads: the drug-name extractions the pinned file states "
                "for mined label texts, exactly as the file states them.",
                limitations=(
                    Limitation(
                        "Model output — chemical named-entity recognition "
                        "with rule-based regexes at the pinned revisions — "
                        "not a curated synonym table; the extractions "
                        "carry no validation this mirror states."
                    ),
                    Limitation(
                        "The file states no study or report key: it "
                        "extracts drugs from label texts as text, and the "
                        "mining links the release builds from these "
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
                    "One row per mined label text, keyed by the label the "
                    "file states; the file states 24,493 such rows."
                ),
            ),
        ),
    )
