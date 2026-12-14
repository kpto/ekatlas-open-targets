"""The pinned per-gene tractability bucket table of the release mirror."""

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


class TargetTractability(Asset):

    options = AssetOptions(
        name="target_tractability",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the per-gene tractability bucket table pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every gene row the pinned tractability file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the tractability bucket table fetch pinned for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="tractability-bucket-table",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "tractability"
            ),
            format="csv",
            members={
                "tractability_rows": "tractability.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the tractability source relation: the per-gene "
                "bucket assessments the pinned file states across its "
                "small-molecule, antibody, protein and other-modality "
                "bucket columns, exactly as the file gives them.",
                limitations=(
                    Limitation(
                        "The file's bucket columns are 0/1 flags whose "
                        "meanings live in the column headers alone; the "
                        "file states no definition of a bucket, no "
                        "expansion of its modality codes and none of the "
                        "judgements the buckets aggregate.",
                    ),
                    Limitation(
                        "The file states 108 columns; this slice reads the "
                        "gene identifier and the 28 bucket columns, and no "
                        "relation here reads the file's IDG, GO, drug-list, "
                        "score or predicted-tractability columns.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file states one row per gene; no two rows share a "
                    "gene identifier."
                ),
                Claim(
                    "Every bucket cell the file states is 0 or 1; the file "
                    "states no empty bucket cell."
                ),
            ),
        ),
    )
