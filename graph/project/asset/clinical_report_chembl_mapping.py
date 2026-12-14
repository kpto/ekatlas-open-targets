"""The pinned clinical-report ChEMBL mapping of the release mirror."""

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


class ClinicalReportChemblMapping(Asset):

    options = AssetOptions(
        name="clinical_report_chembl_mapping",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the clinical-report ChEMBL mapping pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every mapped clinical-report drug row the pinned mapping "
                "states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's clinical-report mapping, staged in "
                "the input mirror for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report"
                / "chembl_mapping.parquet"
            ),
            format="parquet",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the clinical-report drug-mapping source relation the "
                "drug slice reads: the mapped clinical-report drugs the "
                "pinned mapping states, exactly as the mapping states them.",
                limitations=(
                    Limitation(
                        "The mapping is the release pipeline's own resolution "
                        "of clinical-report drugs to ChEMBL accessions; the "
                        "trial texts and name mining behind that resolution "
                        "are not re-derived here."
                    ),
                    Limitation(
                        "The mapping's study, disease and source-name fields "
                        "back no relation here; the slice reads only the "
                        "drug accession."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one Parquet file; the engine's "
                    "Parquet reader reads it as one table."
                ),
                Claim(
                    "One row per mapped clinical-report drug the file "
                    "states; the drug is named by the accession the "
                    "mapping resolved it to."
                ),
            ),
        ),
    )