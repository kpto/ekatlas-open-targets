"""The pinned openFDA drug-approval export of the release mirror."""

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


class DrugsAtFda(Asset):

    options = AssetOptions(
        name="drugs_at_fda",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the openFDA drug-approval export pinned for the Open "
                "Targets 26.12 release mirror, staged as a "
                "zip-compressed JSON document"
            ),
            coverage=(
                "every drug application the pinned document states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the openFDA drug-approval export fetched for this "
                "release (document last_updated 2026-11-16), staged in the "
                "input mirror"
            ),
        ),
        layout=AssetLayout(
            kind="zip-archive",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "clinical_report"
                / "drugs_at_fda.json.zip"
            ),
            format="zip-json-doc-array",
            members={
                "drugs_at_fda_applications": (
                    "drug-drugsfda-0001-of-0001.json#results"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the FDA application source relation the clinical "
                "family reads: every drug application the pinned document "
                "states, exactly as the document states them.",
                limitations=(
                    Limitation(
                        "The document's applications carry nested product "
                        "and submission detail — brand names, marketing "
                        "statuses, dosage forms, routes, active "
                        "ingredients, submission histories — and, for "
                        "some applications, an openfda block; this slice "
                        "reads only the application number and the sponsor "
                        "name, and the nested detail backs no relation."
                    ),
                    Limitation(
                        "The release's FDA report rows (5,820) are a "
                        "filtered subset of the 29,460 applications the "
                        "document states; the filter is policy the pinned "
                        "inputs do not state and is not re-derived here."
                    ),
                    Limitation(
                        "An API export snapshot: it states the FDA "
                        "content as of its last_updated date, not current "
                        "FDA content."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The archive holds one JSON document whose 'results' "
                    "array states one application per entry; the decoder "
                    "unnests that array."
                ),
                Claim(
                    "The document states 29,460 applications, each keyed "
                    "by a unique application number, and declares that "
                    "total in its meta block; the decoder checks its "
                    "unnested row count against it."
                ),
            ),
        ),
    )
