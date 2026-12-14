"""The pinned AlphaMissense prediction files of the release mirror."""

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


class AlphaMissense(Asset):

    options = AssetOptions(
        name="alphamissense",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the AlphaMissense missense pathogenicity prediction files "
                "pinned for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every variant-and-transcript prediction the two pinned "
                "files state"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the DeepMind AlphaMissense hg38 prediction files fetched "
                "for this release"
            ),
        ),
        layout=AssetLayout(
            kind="alphamissense-tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "variant" / "alphamissense"
            ),
            format="alphamissense-tsv",
            members={
                "alphamissense_canonical_predictions": (
                    "AlphaMissense_hg38.tsv.gz"
                ),
                "alphamissense_isoform_predictions": (
                    "AlphaMissense_isoforms_hg38.tsv.gz"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the variant annotation slice's AlphaMissense source "
                "relations: the per-variant missense pathogenicity "
                "predictions the two pinned files state, exactly as the "
                "files state them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the DeepMind predictions "
                        "over GENCODE V32 coding transcripts on hg38; it "
                        "does not state current AlphaMissense content."
                    ),
                    Limitation(
                        "The positional read types the files' full rows; "
                        "the genome, UniProt accession and protein change "
                        "columns feed no derived relation here."
                    ),
                    Limitation(
                        "The two files partition the transcripts they "
                        "predict: the canonical file states each UniProt "
                        "protein's canonical isoform, the isoform file the "
                        "other coding transcripts. Where both state one "
                        "(variant, transcript) prediction, the release "
                        "keeps the canonical file's row; no file here "
                        "resolves the overlap."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each file is a gzipped, tab-separated text: four "
                    "comment lines, then headerless rows in the column "
                    "order the comment header names; the decoder skips "
                    "the comment lines and reads the rest positionally."
                ),
                Claim(
                    "The canonical file states one row per (variant, "
                    "transcript) prediction; the isoform file repeats "
                    "some rows verbatim, stating each of its (variant, "
                    "transcript) predictions more than once."
                ),
                Claim(
                    "The files state the chromosome with a chr prefix "
                    "(chrM for MT), the position and both alleles, the "
                    "transcript identifier with its version suffix, the "
                    "pathogenicity score in [0, 1] and the three-way "
                    "classification likely_pathogenic, ambiguous or "
                    "likely_benign."
                ),
            ),
        ),
    )
