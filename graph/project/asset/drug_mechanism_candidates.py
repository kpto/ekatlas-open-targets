"""The pinned mechanism-candidate intermediate of the release mirror."""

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


class DrugMechanismCandidates(Asset):

    options = AssetOptions(
        name="drug_mechanism_candidates",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the drug mechanism-candidate intermediate pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every mechanism candidate the pinned intermediate states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's trial-and-literature mechanism "
                "candidate extraction, resolved to ChEMBL accessions and "
                "fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate"
                / "drug_mechanism_of_action_candidates"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the mechanism-candidate source relation the drug "
                "family reads: every trial-or-literature mechanism candidate "
                "the pinned intermediate states for a drug, with the "
                "accessions and target genes the pipeline resolved, exactly "
                "as the intermediate states them.",
                limitations=(
                    Limitation(
                        "The release pipeline's own candidate extraction, "
                        "not a curated mechanism registry: the trial-text "
                        "and literature inputs it extracted, and the name-"
                        "to-accession resolution it ran, are not re-derived "
                        "here."
                    ),
                    Limitation(
                        "The intermediate states candidates pre-gate: the "
                        "release's publication gate (its confidence and "
                        "stage policy) is what separates these candidates "
                        "from the published dataset, and the gate's "
                        "constants are not in the mirror."
                    ),
                    Limitation(
                        "The curated ChEMBL mechanism regime is outside the "
                        "intermediate: the release's ChEMBL dump is a "
                        "binary Postgres archive this graph does not decode."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet part per file; the "
                    "engine's Parquet reader reads the directory as one "
                    "table."
                ),
                Claim(
                    "One row per mechanism candidate the intermediate "
                    "states; the drug is named by the accessions the "
                    "pipeline resolved for it."
                ),
            ),
        ),
    )
