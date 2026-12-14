"""The pinned EVA evidence file of the release mirror."""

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


class Eva(Asset):

    options = AssetOptions(
        name="eva",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the EVA evidence file pinned for the Open Targets 26.12 "
                "release mirror"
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
                "eva_variant_identifiers": "eva.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the variant index's EVA source relation: the variant "
                "identifiers the pinned EVA file states, exactly as the file "
                "states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence mirror; "
                        "it does not state current EVA content."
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