"""The pinned IMPC mouse-model phenotype file of the release mirror."""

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


class ImpcMouseModels(Asset):

    options = AssetOptions(
        name="impc_mouse_models",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the IMPC mouse-model phenotype file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every mouse-model phenotype annotation the pinned file "
                "states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the IMPC mouse-model file fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "impc" / "mouse_model.csv"
            ),
            format="csv",
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the mouse-model observation source relation: every "
                "mouse-model phenotype annotation the pinned file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the IMPC file; it does not "
                        "state current IMPC content."
                    ),
                    Limitation(
                        "The file states each model's phenotypes as one "
                        "comma-separated list; the list is the file's own "
                        "composition and stays one field here."
                    ),
                    Limitation(
                        "The IMPC directory's other files — the MP "
                        "ontology export, the phenotype vocabulary, the "
                        "MGI cross-references and the MGI report files — "
                        "back no relation this slice reads."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is comma-separated with a header row: one "
                    "row per mouse-model annotation, keyed by the model "
                    "accession the file states."
                ),
            ),
        ),
    )