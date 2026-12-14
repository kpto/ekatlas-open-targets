"""The pinned CRISPRbrain per-study hit tables of the release mirror."""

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


class CrisprBrainStudies(Asset):

    options = AssetOptions(
        name="crispr_brain_studies",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the per-study CRISPRbrain hit tables pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every row of all 54 pinned study files — 5,190,378 rows, "
                "measured"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the CRISPRbrain per-study hit tables the mirror fetched for "
                "release 26.12; each file's name stem is one screen the "
                "metadata document names"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "crispr_screens"
                / "brain_studies"
            ),
            format="crispr-brain-studies-csv",
            members={
                "crispr_screen_hit_rows": "*.csv.gz",
                "crispr_screen_perturbation_rows": "*.csv.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the two per-study source relations: every row the 45 "
                "hit-list files state, and every row the 9 perturbation-"
                "measurement files state, exactly as the files state them.",
                limitations=(
                    Limitation(
                        "The 54 files state two header shapes that differ "
                        "semantically — 45 files state a 12-column hit-call "
                        "table with a Hit Class column, 9 files state a "
                        "different 7-column perturbation-measurement table "
                        "without one — so each shape is declared as its own "
                        "source relation, and the decoder routes every file "
                        "by the header it states, failing on a header "
                        "neither relation declares."
                    ),
                    Limitation(
                        "The files state no row identifier: the decoder "
                        "states each row's file name stem as its study name, "
                        "which the metadata document's screen keys confirm; "
                        "a renamed file would move its rows' study name."
                    ),
                    Limitation(
                        "The release's downstream policies — keeping only "
                        "the Positive and Negative Hit rows, rescaling the "
                        "stated p-values, joining the curated disease "
                        "mapping and its literature — are not the files' "
                        "statements."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The 54 files are gzipped comma-separated files with a "
                    "header row: 45 state the header Gene, TSS, Phenotype, "
                    "P Value, Gene Score, Hit Class, P Value (-Log10), P "
                    "Value (Signed -Log10), Gene Rank, Gene Score (Size), "
                    "Phenotype (Size), P Value (-Log10) (Size), and 9 state "
                    "Gene, Log2CPM, Log2FC, P Value, FDR, name, P Value "
                    "(Signed -Log10) — measured."
                ),
                Claim(
                    "Every file's name stem is one of the metadata "
                    "document's 54 screen names — measured — and no declared "
                    "column of any file is null on any row, and every "
                    "numeric column casts to its declared type on every "
                    "row — measured."
                ),
            ),
        ),
    )