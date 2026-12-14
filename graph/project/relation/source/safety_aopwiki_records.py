"""The AOP-Wiki event links the pinned document states."""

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


class SafetyAopwikiRecords(SourceRelation[TargetSafetyJson]):
    options = SourceRelationOptions(
        name="safety_aopwiki_records",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene-to-AOP event link the pinned document "
                    "states"
                ),
                identity=("id", "event", "url"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the AOP-Wiki links the pinned document gives: "
                    "for every record it carries, the gene the link states "
                    "the event against, the event text and the AOP page the "
                    "link names.",
                    limitations=(
                        Limitation(
                            "The document's event-identifier field is empty "
                            "on 78 of its 227 records: it states no event "
                            "identity on most records, and none is read "
                            "here.",
                        ),
                        Limitation(
                            "The document flags 173 of its 227 records as "
                            "not human-applicable: most of its links are "
                            "model-organism statements, and the flag is not "
                            "declared here.",
                        ),
                        Limitation(
                            "The document's records carry nested effect and "
                            "biosample objects and a datasource string "
                            "constant across its records; none of them is "
                            "declared here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene-to-AOP link; no two rows share "
                        "the gene, event and AOP-page composition."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the link states for the event."
            ),
            null_meaning="The link states no Ensembl gene identifier.",
        ),
        meaning=Omitted,
    )
    event: Field[str] = field(
        name="event",
        definition=FieldDefinition(
            value=(
                "The adverse outcome event the link states, in the "
                "document's own words."
            ),
            null_meaning="The link states no event.",
        ),
        meaning=Omitted,
    )
    url: Field[str] = field(
        name="url",
        definition=FieldDefinition(
            value=(
                "The AOP-Wiki page the link states for the event."
            ),
            null_meaning="The link states no AOP-Wiki page.",
        ),
        meaning=Omitted,
    )
