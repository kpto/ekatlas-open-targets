"""The STRING evidence relation's published relation."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    INT,
    Limitation,
    Meaning,
    Nullable,
    NullableType,
    Omitted,
    Purpose,
    STR,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.expression.score_as_number import score_as_number
from project.relation.derived.string_interaction_evidence._stage import (
    StringChannelRows,
)

rows = StringChannelRows.row_source()

drop_null_identity: Operation[
    [Selection[str | None]],
    str,
] = Operation(DEFAULT_OPERATIONS["drop_null"])

concat: Operation[
    [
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


class StringInteractionEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="string_interaction_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per evidence channel the pinned STRING "
                    "files state with a positive score for a protein pair "
                    "order"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the evidence the pinned STRING files give for "
                    "their protein pairs: one row per channel the files "
                    "state with a positive score for a pair order — the "
                    "seven channels the detailed file states and the "
                    "homology channel only the full file states — each "
                    "with the score the file states for the channel and "
                    "the pair's combined score.",
                    limitations=(
                        Limitation(
                            "The files state no evidence-entry identity: "
                            "the key is the declared composition of the "
                            "declared source label, the two proteins as "
                            "the files state them and the channel name, "
                            "joined by vertical bars; the label 'string' "
                            "is declared here, not stated by the files.",
                        ),
                        Limitation(
                            "The files state no MI identifiers for their "
                            "channels: no channel-to-MI mapping is "
                            "performed here, and the release's mapping is "
                            "not restated.",
                        ),
                        Limitation(
                            "The scores are on the files' own integer "
                            "scales — channel scores and the combined "
                            "score alike; no rescaling is declared, and "
                            "the export stream's scores sit on a "
                            "different scale in the same columns.",
                        ),
                        Limitation(
                            "A channel the file states as zero states no "
                            "evidence and appears in no row; a pair whose "
                            "channels are all zero appears with no "
                            "evidence row, though its statement stands.",
                        ),
                        Limitation(
                            "The two files' shared channels are stated "
                            "from the detailed file; homology is stated "
                            "from the full file, which states it alone. "
                            "The full file's transferred channel variants "
                            "are not restated.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one channel the pinned STRING files "
                        "state with a positive score for one pair order; "
                        "no two rows share the declared key."
                    ),
                    Claim(
                        "Every row carries the channel score and the "
                        "pair's combined score as the file states them."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        concat(
            value_expression("string"),
            value_expression("|"),
            rows.shape.protein1,
            value_expression("|"),
            rows.shape.protein2,
            value_expression("|"),
            rows.shape.channel,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the declared source label, the "
            "two proteins as the files state them and the channel name, "
            "joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        value_expression("string"),
        definition=FieldDefinition(
            "The declared source label for the evidence: the files state "
            "no source name of their own.",
        ),
        meaning=Omitted,
    )
    database_version = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The source's database version: the STRING files state none, "
            "the version belongs to the pinning.",
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        rows.shape.protein1,
        definition=FieldDefinition(
            "The first protein's identity, as the files state it.",
        ),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        rows.shape.protein2.apply(drop_null_identity),
        definition=FieldDefinition(
            value=(
                "The second protein's identity, as the files state it; a "
                "channel row the files state without one would be outside "
                "this relation, and the pinned files state none."
            ),
        ),
        meaning=Omitted,
    )
    pair_score = computed_field(
        score_as_number(rows.shape.pair_score),
        definition=FieldDefinition(
            "The pair's combined score, as the file states it, stated as "
            "a real number on the file's own integer scale.",
        ),
        meaning=Omitted,
    )
    evidence_score = computed_field(
        score_as_number(rows.shape.channel_score),
        definition=FieldDefinition(
            "The channel score the file states for the evidence, stated "
            "as a real number on the file's own integer scale.",
        ),
        meaning=Omitted,
    )
    detection_method = computed_field(
        rows.shape.channel,
        definition=FieldDefinition(
            "The detection method of the evidence: the channel name the "
            "file states.",
        ),
        meaning=Omitted,
    )
    detection_method_mi = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The detection method's MI identifier: the files state none "
            "for their channels.",
        ),
        meaning=Omitted,
    )
    pubmed_id = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The publication supporting the evidence: the files state "
            "none.",
        ),
        meaning=Omitted,
    )
    interaction_identifier = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "An interaction identifier for the evidence: the files state "
            "none.",
        ),
        meaning=Omitted,
    )
    expansion_method_mi = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The expansion method's MI identifier: the files state "
            "none.",
        ),
        meaning=Omitted,
    )
    expansion_method = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The expansion method: the files state none.",
        ),
        meaning=Omitted,
    )
    host_organism_tax_id = computed_field(
        value_expression(None, logical_type=NullableType(INT)),
        definition=FieldDefinition(
            "The host organism's taxon identifier: the files state none.",
        ),
        meaning=Omitted,
    )
    host_organism = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The host organism's scientific name: the files state none.",
        ),
        meaning=Omitted,
    )
    interaction_type_mi = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The interaction type's MI identifier: the files state none.",
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The interaction type: the files state none.",
        ),
        meaning=Omitted,
    )