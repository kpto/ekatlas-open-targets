"""The pinned prioritisation-input files of the release mirror."""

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


class TargetPrioritisationInputs(Asset):

    options = AssetOptions(
        name="target_prioritisation_inputs",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the prioritisation input files pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every row each of the two pinned files states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the prioritisation input fetch pinned for this release"
            ),
        ),
        layout=AssetLayout(
            kind="prioritisation-inputs",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target_prioritisation"
            ),
            format="csv",
            members={
                "mouse_phenotype_term_scores": "mouse_pheno_scores.csv",
                "uniprot_subcellular_locations": (
                    "uniprot_locations.tsv.gz"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the two prioritisation-input source relations: the "
                "mouse-phenotype term scores and the UniProt "
                "subcellular-location vocabulary the pinned files state, "
                "exactly as the files give them.",
                limitations=(
                    Limitation(
                        "Neither file carries a target key: both state "
                        "term-level content the published per-target "
                        "prioritisation table consumes, and no per-target "
                        "attribute is derivable from them alone.",
                    ),
                    Limitation(
                        "The mouse-phenotype file carries a fourth, unnamed "
                        "column: empty on 27 of its 28 rows and '*' on the "
                        "row for MP:0005386. No relation reads that column.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each file states one row per term it carries; no two "
                    "rows share a term identifier."
                ),
            ),
        ),
    )
