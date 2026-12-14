"""The pinned ENCODE rE2G candidate enhancer-gene link files."""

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


class EncodeRe2G(Asset):

    options = AssetOptions(
        name="encode_re2g",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the ENCODE rE2G candidate enhancer-gene link files pinned "
                "for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every candidate link the 1,458 pinned rE2G files state — "
                "the release the mirror fetched, reference PMID 38014075"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the rE2G element-gene link files the mirror fetched for "
                "release 26.12; the mirror's download manifest dates the "
                "fetch 2026-11-17"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "encode" / "rE2G"
            ),
            format="encode-re2g-tsv",
            members={
                "encode_re2g_rows": "datasets/*.bed.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the rE2G candidate-link source relation: every "
                "candidate enhancer-gene link the pinned files state, "
                "exactly as the files state them.",
                limitations=(
                    Limitation(
                        "The mirror fetched 1,458 of the release's files; "
                        "its download manifest records a fetch query "
                        "excluding two ENCODE accessions, and links only "
                        "those two files would have stated are absent "
                        "here."
                    ),
                    Limitation(
                        "The files' .bed.gz extension hides a headered "
                        "tab-separated format; the extension is not the "
                        "format's identity."
                    ),
                    Limitation(
                        "The directory's biosample mapping — cell-type "
                        "name to Cell Line or Uberon identifier with a "
                        "confidence label — and the download manifest "
                        "back no relation this slice reads; the "
                        "biosample resolution is the biosample slice's."
                    ),
                    Limitation(
                        "The files state no row identifier, no publication "
                        "field and no quality-control flag; the release's "
                        "computed identifiers, its hardcoded publication "
                        "and its nine QC flags are not the files' "
                        "statements."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each pinned file is a gzipped, tab-separated file "
                    "with a header row; every one of the 1,458 files "
                    "states the same 19 columns, measured."
                ),
                Claim(
                    "The files state the interval's chromosome as chr1 to "
                    "chr22 or chrX — no Y or MT chromosome appears, "
                    "measured — and the interval class as genic, "
                    "intergenic or promoter, measured."
                ),
            ),
        ),
    )