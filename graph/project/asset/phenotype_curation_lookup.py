"""The pinned phenotype-curation lookup of the release mirror."""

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


class PhenotypeCurationLookup(Asset):

    options = AssetOptions(
        name="phenotype_curation_lookup",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the phenotype-curation lookup pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every annotation text the pinned lookup curates"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release's hand-maintained phenotype curation lookup, "
                "staged in the input mirror"
            ),
        ),
        layout=AssetLayout(
            kind="json",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "pharmacogenetics"
                / "phenotypes.json"
            ),
            format="json",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the phenotype-lookup source relation the drug family "
                "reads: every annotation text the pinned curation lookup "
                "states the curated phenotype readings for, exactly as the "
                "lookup states them.",
                limitations=(
                    Limitation(
                        "A hand-maintained curation: the curated readings "
                        "are the curators' claim about an annotation text, "
                        "not a ClinPGx statement."
                    ),
                    Limitation(
                        "The lookup states no row identifier: an annotation "
                        "text may appear more than once, with different "
                        "curated reading lists."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The locator states one JSON file; the engine's JSON "
                    "reader reads it as one table."
                ),
                Claim(
                    "One row per curated annotation text the lookup "
                    "states, with the phenotype readings curated for it."
                ),
            ),
        ),
    )
