"""The interaction-evidence relation: the two declared streams in one
relation."""

from typing import cast

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    RowSource,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.derived.intact_interaction_evidence.relation import (
    IntactInteractionEvidence,
)
from project.relation.derived.string_interaction_evidence.relation import (
    StringInteractionEvidence,
)

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])

coalesce: Operation[
    [Selection[Nullable[str]], Selection[str]],
    str,
] = Operation(DEFAULT_OPERATIONS["coalesce"])

evidence_rows = IntactInteractionEvidence.row_source().union(
    cast(
        RowSource[IntactInteractionEvidence],
        StringInteractionEvidence.row_source(),
    ),
)


class InteractionEvidence(DerivedRelation(evidence_rows)):
    options = DerivedRelationOptions(
        name="interaction_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per evidence entry the pinned IntAct export "
                    "states for a statement naming both of its "
                    "interactors and one row per positive evidence "
                    "channel the pinned STRING files state for a protein "
                    "pair order"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the evidence the pinned sources give for "
                    "their stated interactions in one relation: the "
                    "IntAct export's MI-annotated evidence entries and "
                    "the STRING files' positive evidence channels, each "
                    "row naming the source that states it, the pair it "
                    "supports by the two interactor identities, and the "
                    "entry's stated fields and scores.",
                    limitations=(
                        Limitation(
                            "One relation carries two evidence models — "
                            "curated MI-annotated experiments and "
                            "statistical channels — distinguished by the "
                            "source value: the export's fields are null "
                            "on channel rows and the channels' absent "
                            "fields are null on entry rows. The release's "
                            "one-table diagonal union is stated, but its "
                            "channel-to-MI mapping and score rescaling "
                            "are not restated.",
                        ),
                        Limitation(
                            "The sources state no evidence-entry "
                            "identity: the declared composition of the "
                            "source label, the two interactor identities, "
                            "the stated interaction identifier, the "
                            "detection method and the publication is the "
                            "identity; identically-stated entries share "
                            "one key — 558 in the pinned export — and "
                            "the 309 entries the export states without a "
                            "second interactor identity are outside the "
                            "export stream.",
                        ),
                        Limitation(
                            "An evidence row names the pair it supports "
                            "by source and the two interactor identities; "
                            "where the export states several "
                            "role-distinct statements for one pair, the "
                            "evidence links to each of them, and no row "
                            "resolves an interactor to a platform "
                            "identity.",
                        ),
                        Limitation(
                            "The scores each row carries are the scores "
                            "its source states, on the sources' own "
                            "scales — the export's decimal interaction "
                            "score and STRING's integer channel and "
                            "combined scores — and are not confidence "
                            "measures.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one evidence statement a pinned "
                        "source makes in support of an interaction "
                        "between two molecules."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        concat(
            evidence_rows.shape.source,
            value_expression("|"),
            evidence_rows.shape.interactor_a,
            value_expression("|"),
            evidence_rows.shape.interactor_b,
            value_expression("|"),
            evidence_rows.shape.interaction_identifier.apply(
                coalesce, value_expression(""),
            ),
            value_expression("|"),
            evidence_rows.shape.detection_method,
            value_expression("|"),
            evidence_rows.shape.pubmed_id.apply(
                coalesce, value_expression(""),
            ),
        ),
        definition=FieldDefinition(
            "The declared evidence key: the source label, the two "
            "interactor identities, the stated interaction identifier, "
            "the detection method and the publication, joined by "
            "vertical bars, the absent parts stated empty.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        evidence_rows.shape.source,
        definition=FieldDefinition(
            "The source label that states the evidence: intact, reactome "
            "or signor for the export's entries, the declared 'string' "
            "for the channels.",
        ),
        meaning=Omitted,
    )
    database_version = computed_field(
        evidence_rows.shape.database_version,
        definition=FieldDefinition(
            "The database version the export states for its source "
            "label; the STRING files state none.",
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        evidence_rows.shape.interactor_a,
        definition=FieldDefinition(
            "The first interactor's identity, as the stating source "
            "names it.",
        ),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        evidence_rows.shape.interactor_b,
        definition=FieldDefinition(
            "The second interactor's identity, as the stating source "
            "names it.",
        ),
        meaning=Omitted,
    )
    pair_score = computed_field(
        evidence_rows.shape.pair_score,
        definition=FieldDefinition(
            "The score the stating source gives the pair: the export's "
            "interaction score or STRING's combined score.",
        ),
        meaning=Omitted,
    )
    evidence_score = computed_field(
        evidence_rows.shape.evidence_score,
        definition=FieldDefinition(
            "The score the stating source gives the evidence itself: "
            "STRING's channel score; the export states none.",
        ),
        meaning=Omitted,
    )
    detection_method = computed_field(
        evidence_rows.shape.detection_method,
        definition=FieldDefinition(
            "The detection method the stating source gives the evidence: "
            "the export's interaction detection method or the STRING "
            "channel name.",
        ),
        meaning=Omitted,
    )
    detection_method_mi = computed_field(
        evidence_rows.shape.detection_method_mi,
        definition=FieldDefinition(
            "The detection method's MI identifier the export states; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    pubmed_id = computed_field(
        evidence_rows.shape.pubmed_id,
        definition=FieldDefinition(
            "The publication the export states for the entry; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    interaction_identifier = computed_field(
        evidence_rows.shape.interaction_identifier,
        definition=FieldDefinition(
            "The EBI interaction identifier the export states; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    expansion_method_mi = computed_field(
        evidence_rows.shape.expansion_method_mi,
        definition=FieldDefinition(
            "The expansion method's MI identifier the export states; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    expansion_method = computed_field(
        evidence_rows.shape.expansion_method,
        definition=FieldDefinition(
            "The expansion method the export states; the STRING files "
            "state none.",
        ),
        meaning=Omitted,
    )
    host_organism_tax_id = computed_field(
        evidence_rows.shape.host_organism_tax_id,
        definition=FieldDefinition(
            "The host organism's taxon identifier the export states; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    host_organism = computed_field(
        evidence_rows.shape.host_organism,
        definition=FieldDefinition(
            "The host organism's scientific name the export states; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    interaction_type_mi = computed_field(
        evidence_rows.shape.interaction_type_mi,
        definition=FieldDefinition(
            "The interaction type's MI identifier the export states; the "
            "STRING files state none.",
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        evidence_rows.shape.interaction_type,
        definition=FieldDefinition(
            "The interaction type the export states; the STRING files "
            "state none.",
        ),
        meaning=Omitted,
    )