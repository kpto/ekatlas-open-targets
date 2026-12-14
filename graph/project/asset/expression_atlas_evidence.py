"""The pinned Expression Atlas evidence export of the release mirror."""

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


class ExpressionAtlasEvidence(Asset):

    options = AssetOptions(
        name="expression_atlas_evidence",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Expression Atlas differential-expression evidence "
                "export pinned for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every differential-expression evidence row the pinned "
                "export states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the pre-shaped differential-expression evidence export "
                "fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence"
            ),
            format="parquet",
            members={
                "expression_atlas_evidence_rows": "atlas.parquet",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the Expression Atlas evidence source relation: the "
                "differential-expression evidence rows the pinned export "
                "states, exactly as the export states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence "
                        "mirror; it does not state current Expression "
                        "Atlas content."
                    ),
                    Limitation(
                        "The export is pre-shaped: the per-study expression "
                        "data behind its statistics are not read by this "
                        "slice, and the differential-expression computation "
                        "is upstream of the pinned input."
                    ),
                    Limitation(
                        "The export states no row identity and carries no "
                        "score column: its rows state the study, the "
                        "contrast, the statistic it names resourceScore, "
                        "the fold change and the confidence category, and "
                        "nothing about the statement's strength."
                    ),
                    Limitation(
                        "The export's rows arrive already harmonised: they "
                        "carry Ensembl gene identifiers and mapped disease "
                        "identifiers an upstream export resolved; the "
                        "pinned inputs do not document that resolution."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is a single Apache Parquet export; the "
                    "engine's Parquet reader decodes it."
                ),
                Claim(
                    "Every stated row carries the same datasource label "
                    "'expression_atlas' and the same datatype "
                    "'rna_expression'."
                ),
            ),
        ),
    )
