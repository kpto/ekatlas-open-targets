"""The pinned STRING v12.5 human link files of the release mirror."""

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


class InteractionString(Asset):

    options = AssetOptions(
        name="interaction_string",
        version="12.5",
        profile=AssetProfile(
            subject=(
                "the STRING v12.5 human protein link files pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every human protein pair the two link files state, in "
                "each order they state, with the channel scores each file "
                "states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the STRING v12.5 human link files fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "interaction"
            ),
            format="space-tsv",
            members={
                "string_links_detailed": "string-links-detailed.txt.gz",
                "string_links_full": "string-links-full.txt.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the two STRING link source relations: the pair "
                "scores and channel scores the two files state for human "
                "protein pairs, exactly as the files state them.",
                limitations=(
                    Limitation(
                        "The two files state the same pair set — one row "
                        "per pair per order — and the same combined score "
                        "for every pair, but they state the per-channel "
                        "scores differently; the full file additionally "
                        "states a homology channel and transferred "
                        "variants of the channels the detailed file does "
                        "not state. A slice stating both files' channels "
                        "states two statements where the files disagree.",
                    ),
                    Limitation(
                        "The files state no source name, no version of "
                        "their own and no row identity; the version "
                        "belongs to the pinning, and any source label or "
                        "row key a slice uses is declared, not stated.",
                    ),
                    Limitation(
                        "The files are space-delimited with a header row; "
                        "the engine's CSV reader cannot auto-detect the "
                        "delimiter, so the project's space-delimited TSV "
                        "adapter decodes them.",
                    ),
                    Limitation(
                        "A pinned v12.5 snapshot; it does not state "
                        "current STRING content.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each file states one row per human protein pair per "
                    "order; the pair identifiers carry the 9606 species "
                    "tag as part of the stated identifier.",
                ),
                Claim(
                    "Each file's columns are named by its own header row; "
                    "the relations read the columns the file names, not "
                    "positions.",
                ),
            ),
        ),
    )