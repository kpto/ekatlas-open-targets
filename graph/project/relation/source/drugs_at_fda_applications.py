"""The drug applications the pinned openFDA document states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.drugs_at_fda import DrugsAtFda


class DrugsAtFdaApplications(SourceRelation[DrugsAtFda]):
    options = SourceRelationOptions(
        name="drugs_at_fda_applications",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per drug application the pinned openFDA "
                    "document states"
                ),
                identity=("application_number",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the FDA provider's application layer: every "
                    "drug application the pinned document states, with "
                    "the application number and the sponsor name the "
                    "document gives it.",
                    limitations=(
                        Limitation(
                            "The release's FDA report rows (5,820) are a "
                            "filtered subset of the 29,460 applications "
                            "the document states; the filter is policy "
                            "the pinned inputs do not state, and this "
                            "relation states every application the "
                            "document states."
                        ),
                        Limitation(
                            "The document's nested product and submission "
                            "detail — brand names, marketing statuses, "
                            "dosage forms, routes, active ingredients, "
                            "submission histories — backs no relation "
                            "here; an application row asserts only that "
                            "the FDA document states the application, "
                            "not its approval, marketing or indication "
                            "content."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one drug application; no two rows "
                        "share the application number."
                    ),
                ),
            ),
        ),
    )

    application_number: Field[str] = field(
        name="application_number",
        definition=FieldDefinition(
            value=(
                "The FDA application number the document states for the "
                "application, the document's own key for it."
            ),
            null_meaning="The document states no application number.",
        ),
        meaning=Omitted,
    )
    sponsor_name: Field[str] = field(
        name="sponsor_name",
        definition=FieldDefinition(
            value=(
                "The sponsor name the document states for the "
                "application."
            ),
            null_meaning="The document states no sponsor name.",
        ),
        meaning=Omitted,
    )
