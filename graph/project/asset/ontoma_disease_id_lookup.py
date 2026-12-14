"""The pinned OnToma disease identifier lookup table of the release mirror."""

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


class OntomaDiseaseIdLookupTable(Asset):

    options = AssetOptions(
        name="ontoma_disease_id_lookup_table",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the OnToma disease identifier lookup pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every normalised source disease identifier the pinned "
                "lookup table states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the release pipeline's OnToma lookup intermediate, fetched "
                "for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "intermediate" / "ontoma"
            ),
            format="parquet",
            members={
                "ontoma_disease_id_lookup": "disease_id_lookup_table.parquet",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the disease-identifier lookup source relation: every "
                "normalised source disease identifier the pinned lookup "
                "table states and the disease CURIEs it resolves the "
                "identifier to, exactly as the table states them.",
                limitations=(
                    Limitation(
                        "A validated intermediate of the release pipeline, "
                        "not OnToma itself; the NLP machinery that normalised "
                        "the table's keys is not re-derived here."
                    ),
                    Limitation(
                        "The directory's label and drug lookup tables back "
                        "no relation here: their keys are normalised on a "
                        "text track this slice does not re-run, so a "
                        "source-side query cannot reproduce them."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The pinned table states one row per normalised source "
                    "identifier and a kind and a type beside each key; the "
                    "identifier rows resolve the key to one or more disease "
                    "CURIEs, each naming the source of the resolution."
                ),
            ),
        ),
    )
