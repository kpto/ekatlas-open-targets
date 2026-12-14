"""The pinned curated cancer-type-to-disease mapping of the release mirror."""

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


class CancerTypeDiseaseMapping(Asset):

    options = AssetOptions(
        name="cancer_type_disease_mapping",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the curated cancer-type-to-disease mapping pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every cancer type acronym the pinned mapping file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the consortium's curated mapping file fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "ot_curation" / "mappings" / "disease"
            ),
            format="csv",
            members={
                "cancer_type_disease_mappings": "cancer2EFO_mappings.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the cancer-type mapping source relation: every cancer "
                "type acronym the pinned mapping states and the disease "
                "identifier it maps the acronym to, exactly as the file "
                "states them.",
                limitations=(
                    Limitation(
                        "A curated mapping of the release mirror; it states "
                        "the consortium's curation, not an ontology's own "
                        "equivalence."
                    ),
                    Limitation(
                        "The file carries cancer-type and disease name "
                        "columns and a provenance column beyond the acronym "
                        "and the identifier; those columns back no relation "
                        "here."
                    ),
                    Limitation(
                        "The directory's other curation files back no "
                        "relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is tab-separated with a header row; the "
                    "engine's CSV reader decodes it."
                ),
                Claim(
                    "The pinned file states one row per cancer type "
                    "acronym, and no acronym is stated twice with a "
                    "different disease identifier."
                ),
            ),
        ),
    )
