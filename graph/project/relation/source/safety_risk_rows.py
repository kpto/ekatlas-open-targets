"""The curated safety-risk rows the pinned safety file states."""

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

from project.asset.target_safety_tabular import TargetSafetyTabular


class SafetyRiskRows(SourceRelation[TargetSafetyTabular]):
    options = SourceRelationOptions(
        name="safety_risk_rows",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per curated safety risk the pinned file states"
                ),
                identity=("ensemblId", "event", "eventId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the curated safety risks the pinned file gives: "
                    "for every gene the file carries, the risk event it "
                    "states with its event identifier and the liability "
                    "note behind it.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier column; the "
                            "gene, event and event-identifier composition "
                            "is the file's own key, measured distinct on "
                            "every row.",
                        ),
                        Limitation(
                            "The file states no URL on any of its rows; "
                            "the reference column names the literature but "
                            "no link is given.",
                        ),
                        Limitation(
                            "The file's biological-system, liability and "
                            "target-symbol columns are not read here; the "
                            "relation states the risk identity and its "
                            "stated identifiers only.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curated risk; no two rows share the "
                        "gene, event and event-identifier composition."
                    ),
                ),
            ),
        ),
    )

    ensembl_id: Field[str] = field(
        name="ensemblId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the file states for the risk."
            ),
            null_meaning=(
                "The file states no Ensembl gene identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    event: Field[str] = field(
        name="event",
        definition=FieldDefinition(
            value=(
                "The safety risk event the file states for the gene, in the "
                "file's own words."
            ),
            null_meaning="The file states no event for this row.",
        ),
        meaning=Omitted,
    )
    event_id: Field[str] = field(
        name="eventId",
        definition=FieldDefinition(
            value=(
                "The event identifier the file states for the risk, in the "
                "file's own ontology vocabulary."
            ),
            null_meaning="The file states no event identifier for this row.",
        ),
        meaning=Omitted,
    )
