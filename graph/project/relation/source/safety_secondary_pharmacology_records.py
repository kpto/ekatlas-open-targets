"""The secondary-pharmacology records the pinned document states."""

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

from project.asset.target_safety_json import TargetSafetyJson


class SafetySecondaryPharmacologyRecords(
    SourceRelation[TargetSafetyJson]
):
    options = SourceRelationOptions(
        name="safety_secondary_pharmacology_records",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per secondary-pharmacology record the pinned "
                    "document states"
                ),
                identity=("id", "event", "eventId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the secondary-pharmacology observations the "
                    "pinned document gives: for every record it carries, "
                    "the gene it states the observation against, the event "
                    "text and the event identifier.",
                    limitations=(
                        Limitation(
                            "The document's records carry nested effect, "
                            "biosample and study objects, and a datasource "
                            "string constant across its records; none of "
                            "them is declared here.",
                        ),
                        Limitation(
                            "The document states no URL and no "
                            "human-applicability flag; the literature field "
                            "is stated on every record but is not read "
                            "here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one record; no two rows share the gene, "
                        "event and event-identifier composition."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the record states for the "
                "observation."
            ),
            null_meaning=(
                "The record states no Ensembl gene identifier."
            ),
        ),
        meaning=Omitted,
    )
    event: Field[str] = field(
        name="event",
        definition=FieldDefinition(
            value=(
                "The safety event the record states, in the document's own "
                "words."
            ),
            null_meaning="The record states no event.",
        ),
        meaning=Omitted,
    )
    event_id: Field[str] = field(
        name="eventId",
        definition=FieldDefinition(
            value=(
                "The event identifier the record states, in the document's "
                "own ontology vocabulary."
            ),
            null_meaning="The record states no event identifier.",
        ),
        meaning=Omitted,
    )
