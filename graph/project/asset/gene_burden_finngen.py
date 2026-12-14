"""The pinned FinnGen gene-burden sub-source of the release mirror."""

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


class GeneBurdenFinngen(Asset):

    options = AssetOptions(
        name="gene_burden_finngen",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the FinnGen gene-burden sub-source pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every variant-phenotype association the pinned file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the FinnGen burden export fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "gene_burden" / "finngen"
            ),
            format="csv",
            members={
                "gene_burden_finngen_rows": "finngen.txt.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the FinnGen burden source relation: every "
                "variant-phenotype association the pinned file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the FinnGen export; it does "
                        "not state current FinnGen content."
                    ),
                    Limitation(
                        "The file states association statistics without any "
                        "significance flag: which tests count as evidence is "
                        "a policy the file does not state."
                    ),
                    Limitation(
                        "The sub-source's phenotype manifest and the "
                        "directory's other burden sub-sources back no "
                        "relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is gzip-compressed, tab-separated with a "
                    "header row; the engine's CSV reader decodes it."
                ),
                Claim(
                    "The file states one row per phenotype-variant pair; no "
                    "pair is stated twice."
                ),
            ),
        ),
    )