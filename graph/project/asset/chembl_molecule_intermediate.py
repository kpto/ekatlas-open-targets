"""The pinned chembl_molecule intermediate of the release mirror."""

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


class ChemblMoleculeIntermediate(Asset):

    options = AssetOptions(
        name="chembl_molecule_intermediate",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the chembl_molecule intermediate pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every ChEMBL molecule row the pinned intermediate states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's validated intermediate, fetched for "
                "this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate" / "chembl_molecule"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the drug slice's molecule source relation: every "
                "ChEMBL molecule row the pinned intermediate states, exactly "
                "as the intermediate states them.",
                limitations=(
                    Limitation(
                        "A validated intermediate of the release pipeline, "
                        "not the ChEMBL release itself: the molecule tables, "
                        "synonyms and hierarchy it was built from are not "
                        "re-decoded here."
                    ),
                    Limitation(
                        "The release's chembl.tar.gz Postgres dump is not "
                        "decoded for this slice; the intermediate supersedes "
                        "it for the declared fields."
                    ),
                    Limitation(
                        "Only the declared fields are in scope; the "
                        "intermediate's structure, synonym, hierarchy and "
                        "alert fields back no relation here."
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
                    "One row per ChEMBL molecule; the row identifier is the "
                    "CHEMBL accession the intermediate states."
                ),
            ),
        ),
    )