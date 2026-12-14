"""The pinned ClinPGx annotation file of the release mirror."""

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


class ClinpgxAnnotation(Asset):

    options = AssetOptions(
        name="clinpgx_annotation",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the ClinPGx genotype-annotation file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every genotype annotation the pinned file states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "the ClinPGx annotation feed pinned for this release, "
                "staged in the input mirror"
            ),
        ),
        layout=AssetLayout(
            kind="jsonl",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "pharmacogenetics"
                / "clinpgx_annotation.json.gz"
            ),
            format="jsonl",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the ClinPGx annotation source relation the drug "
                "family reads: every genotype annotation the pinned file "
                "states, exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A gzip-compressed JSON Lines file: one JSON object "
                        "per line, and a line may state keys no earlier "
                        "line states; the shipped JSON scan samples one "
                        "schema and fails on such a file, so the family's "
                        "JSON Lines adapter decodes it."
                    ),
                    Limitation(
                        "The file states no row identifier: a genotype "
                        "identifier labels a variant or haplotype, not an "
                        "annotation row, and rows sharing one exist."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row per JSON Lines object the file states."
                ),
            ),
        ),
    )
