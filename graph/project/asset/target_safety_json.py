"""The pinned JSON safety-evidence documents of the release mirror."""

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


class TargetSafetyJson(Asset):

    options = AssetOptions(
        name="target_safety_json",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the JSON safety-evidence documents pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every record each of the two pinned documents states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the safety evidence document fetch pinned for this release"
            ),
        ),
        layout=AssetLayout(
            kind="safety-evidence-documents",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "safety"
            ),
            format="json",
            members={
                "safety_secondary_pharmacology_records": (
                    "secondary_pharmacology.json"
                ),
                "safety_aopwiki_records": "aopwiki.json",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the two JSON safety source relations: the "
                "secondary-pharmacology observations and the AOP-Wiki event "
                "links the pinned documents state, exactly as the documents "
                "give them.",
                limitations=(
                    Limitation(
                        "One document is JSON Lines, one record per line; "
                        "the other is a single JSON array. The shipped "
                        "reader reads both as records.",
                    ),
                    Limitation(
                        "The records carry nested objects — effects, "
                        "biosamples, studies — that this slice does not "
                        "declare; the relations read the flat gene, event "
                        "and location fields only.",
                    ),
                    Limitation(
                        "The AOP-Wiki document states an event-identifier "
                        "field that is empty on 78 of its 227 records, and "
                        "a human-applicability flag that is false on 173 of "
                        "them; neither field backs a declared field here.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Each document states one safety record per element it "
                    "carries."
                ),
            ),
        ),
    )
