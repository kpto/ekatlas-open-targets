"""The pinned Ensembl variation dump's protein function prediction table."""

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


class ProteinFunctionPredictions(Asset):

    options = AssetOptions(
        name="protein_function_predictions",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Ensembl variation dump's protein function prediction "
                "table pinned for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every prediction-matrix row the pinned table states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the Ensembl release 116 variation database dump fetched "
                "for this release"
            ),
        ),
        layout=AssetLayout(
            kind="ensembl-variation-dump-table",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "variant" / "variation"
            ),
            format="variation-prediction-dump",
            members={
                "protein_function_predictions": (
                    "protein_function_predictions.txt.gz"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "State the per-translation protein function prediction "
                "matrices the pinned variation dump carries: one "
                "gzip-encoded prediction matrix per translation-md5 "
                "identifier and analysis, exactly as the dump states "
                "them.",
                limitations=(
                    Limitation(
                        "The dump keys its matrices by translation-md5 "
                        "identifier, not by genomic variant: no "
                        "per-variant prediction relation can be declared "
                        "from it without the transcript consequences a "
                        "VEP run produces, and this mirror does not run "
                        "VEP."
                    ),
                    Limitation(
                        "The matrix field is an escaped, gzip-encoded "
                        "binary grid; the framework's logical types "
                        "carry no binary unit, so no source relation "
                        "types the matrix here. Decoding it needs a "
                        "decoder module and a typed representation the "
                        "consuming slice must declare."
                    ),
                    Limitation(
                        "The dump's translation-md5 and attribute tables, "
                        "fetched beside this file, name the translations "
                        "and analyses the rows key; they back no relation "
                        "here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is the LOAD DATA text of the variation "
                    "dump's protein function predictions table: one row "
                    "per (translation-md5 identifier, analysis), fields "
                    "tab-separated, the matrix field escaped (NUL, LF, "
                    "TAB and backslash written as escape pairs) and "
                    "gzip-encoded."
                ),
                Claim(
                    "The pinned file states no null matrix: every one of "
                    "its 1,253,883 rows states a matrix, over seven "
                    "analyses the dump's attribute table names."
                ),
            ),
        ),
    )
