"""The pinned AACT drug-entity extraction of the release mirror."""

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


class AactDrugEntities(Asset):

    options = AssetOptions(
        name="aact_drug_entities",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the AACT drug-entity extraction pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every drug label the pinned file normalises"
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
                / "aact_drug_entities"
                / "data.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the drug-entity source relation the clinical family "
                "reads: the drug-name normalisations the pinned file "
                "states for AACT drug labels, exactly as the file states "
                "them.",
                limitations=(
                    Limitation(
                        "Model output — chemical named-entity recognition "
                        "with rule-based regexes at the pinned revisions — "
                        "not a curated synonym table; the normalisations "
                        "carry no validation this mirror states."
                    ),
                    Limitation(
                        "The file states no trial, study or molecule key: "
                        "it normalises drug labels as text, and nothing "
                        "here attaches the normalisations to trials, "
                        "studies or molecules."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per drug label, keyed by the label the file "
                    "states; the file states 42,271 such rows."
                ),
            ),
        ),
    )
