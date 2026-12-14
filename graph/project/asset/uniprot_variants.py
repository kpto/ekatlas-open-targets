"""The pinned UniProt variants evidence file of the release mirror."""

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


class UniProtVariants(Asset):

    options = AssetOptions(
        name="uniprot_variants",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the UniProt variant evidence file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every variant evidence row the pinned file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the newline-delimited JSON evidence file fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="ndjson-gzip",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence"
            ),
            format="json",
            members={
                "uniprot_variant_identifiers": "uniprot_variants.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the variant index's UniProt source relation: the "
                "variant identifiers the pinned UniProt variants file "
                "states, exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence mirror; "
                        "it does not state current UniProt content."
                    ),
                    Limitation(
                        "Only the member the layout names is in scope; the "
                        "evidence fields the file carries beyond the variant "
                        "identifier back no relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is newline-delimited JSON, gzipped: one JSON "
                    "object per line; the engine's JSON reader decodes it."
                ),
                Claim(
                    "The file states no row identity: its rows repeat, and "
                    "some rows name no variant identifier."
                ),
            ),
        ),
    )