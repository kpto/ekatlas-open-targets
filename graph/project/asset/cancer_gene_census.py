"""The pinned COSMIC cancer gene census archive of the release mirror."""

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


class CancerGeneCensus(Asset):

    options = AssetOptions(
        name="cancer_gene_census",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the COSMIC cancer gene census archive pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene-disease census statement the pinned archive "
                "states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the newline-delimited JSON census archive fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="ndjson-gzip",
            locator=str(
                Path(__file__).parents[3] / "source" / "input" / "evidence"
            ),
            format="json",
            members={
                "cancer_gene_census_rows": "cosmic.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the cancer gene census source relation: the census "
                "statements the pinned archive states, exactly as the "
                "archive states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the census archive; it does "
                        "not state current COSMIC content."
                    ),
                    Limitation(
                        "Each statement carries per-consequence sample "
                        "counts as a nested struct; that struct backs no "
                        "relation here."
                    ),
                    Limitation(
                        "The archive's target and disease identifiers are "
                        "resolved upstream; the pinned inputs do not "
                        "document that resolution."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is newline-delimited JSON, gzipped: one JSON "
                    "object per line; the engine's JSON reader decodes it."
                ),
                Claim(
                    "Every stated row carries the same datasource label "
                    "'cancer_gene_census' and datatype 'somatic_mutation'."
                ),
            ),
        ),
    )