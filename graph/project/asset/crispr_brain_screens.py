"""The pinned CRISPRbrain screen metadata document of the release mirror."""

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


class CrisprBrainScreens(Asset):

    options = AssetOptions(
        name="crispr_brain_screens",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the CRISPRbrain screen metadata document pinned for the "
                "Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every screen entry the pinned document states — 54 entries, "
                "measured"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the CRISPRbrain screen metadata the mirror fetched for "
                "release 26.12; the document's own keys name the 54 screens "
                "the mirror pinned hit tables for"
            ),
        ),
        layout=AssetLayout(
            kind="json-gzip",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "crispr_screens"
            ),
            format="crispr-brain-screens-json",
            members={
                "crispr_screen_metadata": "brain_screens.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the CRISPRbrain screen metadata source relation: every "
                "screen entry the pinned document states — the screen name, "
                "the download and hash URLs and the screen's own metadata — "
                "exactly as the document states them.",
                limitations=(
                    Limitation(
                        "The document also states one '__version' key whose "
                        "value is the integer 1, measured: the document's own "
                        "version marker, not a screen entry. The decoder "
                        "checks it and unnests the 54 screen entries only."
                    ),
                    Limitation(
                        "The document states no hit rows, no statistics and "
                        "no disease mapping: those live in the per-study hit "
                        "tables, which this asset does not read."
                    ),
                    Limitation(
                        "The metadata Description is markdown prose; the "
                        "release's study-overview extraction is prose parsing "
                        "this slice does not restate."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The document is one JSON object: 54 keys naming screens, "
                    "each mapping to an entry with the keys download_url, "
                    "hash_download_url and metadata, plus the '__version' "
                    "integer key — measured."
                ),
                Claim(
                    "Every entry's metadata states the same 15 string keys — "
                    "Screen Name, Screen Type, Cell Type, Genotype, CRISPR "
                    "Mode, Libraries Screened, Screen Method, Phenotype, "
                    "Treatment, Lab (Institution), Reference, Link, Pretty "
                    "Name, Description and Reference Link — and every "
                    "metadata 'Screen Name' equals its entry's key, measured."
                ),
            ),
        ),
    )