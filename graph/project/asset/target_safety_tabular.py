"""The pinned tabular safety-evidence files of the release mirror."""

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


class TargetSafetyTabular(Asset):

    options = AssetOptions(
        name="target_safety_tabular",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the tabular safety-evidence files pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every row each of the three pinned tabular files states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the safety evidence table fetch pinned for this release"
            ),
        ),
        layout=AssetLayout(
            kind="safety-evidence-tables",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "safety"
            ),
            format="csv",
            members={
                "safety_adverse_effect_rows": "adverse_effects.tsv",
                "safety_risk_rows": "safety_risks.tsv",
                "safety_toxcast_rows": "toxcast.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the three tabular safety source relations: the "
                "curated adverse-effect rows, the curated risk rows and the "
                "assay-endpoint rows the pinned files state, exactly as the "
                "files give them.",
                limitations=(
                    Limitation(
                        "The three files carry three different evidence "
                        "kinds — curated adverse effects, curated risks and "
                        "assay observations — with different evidential "
                        "weight; one asset backs them because one directory "
                        "pins them, not because the evidence is alike.",
                    ),
                    Limitation(
                        "The files state no row identifier column of their "
                        "own; where a column composition identifies rows, "
                        "the source relation's contract says so, and where "
                        "none does, the contract is omitted.",
                    ),
                    Limitation(
                        "The published reference safety table carries rows "
                        "this slice's files do not state, including "
                        "pharmacogenomics rows; no relation here reads them.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each file states its evidence as flat rows; no file "
                    "carries nested records."
                ),
            ),
        ),
    )
