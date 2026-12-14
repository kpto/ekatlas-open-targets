"""The pinned IntAct interactors export of the release mirror."""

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


class InteractionIntact(Asset):

    options = AssetOptions(
        name="interaction_intact",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the IntAct interactors export pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every interaction statement the export carries, with the "
                "evidence entries nested in each statement"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="the IntAct export fetched for this release",
        ),
        layout=AssetLayout(
            kind="json",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "interaction"
            ),
            format="json",
            members={"intact_interactors": "intact-interactors.json"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the intact_interactors source relation: every "
                "interaction statement the export makes — its two "
                "interactors, the source label, the score and the nested "
                "evidence entries — exactly as the export states them.",
                limitations=(
                    Limitation(
                        "One file carries three source labels: intact "
                        "(740,573 statements), reactome (27,354) and "
                        "signor (19,639), each labelled inside the export "
                        "under source_database. The release presents "
                        "Signor and Reactome as separate sources; here "
                        "they are labels inside this one export, with no "
                        "separate provenance of their own.",
                    ),
                    Limitation(
                        "The reactome and signor statements carry no "
                        "interaction score: the export states their score "
                        "null. Only the intact statements carry scores.",
                    ),
                    Limitation(
                        "The export states non-human interactors as well "
                        "as human ones; the slice states them as the "
                        "export states them, and no human scoping is "
                        "performed here.",
                    ),
                    Limitation(
                        "The export's causal_interaction member is null "
                        "throughout this snapshot; it backs no relation "
                        "here. The export states no interaction "
                        "identifier of its own.",
                    ),
                    Limitation(
                        "A pinned snapshot of the export; it does not "
                        "state current IntAct content.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is newline-delimited JSON: one interaction "
                    "statement per line, each carrying interactorA, "
                    "interactorB, source_info and a nested interaction "
                    "object with its evidence array and interaction "
                    "score; the engine's JSON reader decodes it.",
                ),
                Claim(
                    "Every statement carries at least one evidence entry; "
                    "no statement in the pinned export states an empty "
                    "evidence array.",
                ),
            ),
        ),
    )