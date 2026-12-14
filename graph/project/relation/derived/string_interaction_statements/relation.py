"""The STRING statement relation's published relation."""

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
from project.relation.source.string_links_detailed import StringLinksDetailed

rows = StringLinksDetailed.row_source()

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
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])

drop_null_identity: Operation[
    [Selection[str | None]],
    str,
] = Operation(DEFAULT_OPERATIONS["drop_null"])


class StringInteractionStatements(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="string_interaction_statements",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per protein pair order the pinned STRING "
                    "detailed links file states"
                ),
                identity=("interaction_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the interaction statements the pinned STRING "
                    "file makes: for every protein pair order the file "
                    "states, the two proteins as the file names them — "
                    "carrying the 9606 species tag inside the stated "
                    "identifiers — and the combined score the file gives "
                    "the pair.",
                    limitations=(
                        Limitation(
                            "The file states no source name: the label "
                            "'string' is declared here, not stated by the "
                            "file, and the release's datasource labels "
                            "are not restated beyond this declared one.",
                        ),
                        Limitation(
                            "The file states no row identity: the key is "
                            "the declared composition of the source "
                            "label, the first protein, its role part, the "
                            "second protein and its role part, joined by "
                            "vertical bars; the role parts are the empty "
                            "statement this relation declares, because "
                            "the file states no biological role.",
                        ),
                        Limitation(
                            "The file states no identifier source and no "
                            "separate organism statement: those parts of "
                            "the statement are absent, and the species "
                            "travels inside the identifier as the 9606 "
                            "tag.",
                        ),
                        Limitation(
                            "The relation states a pair row per order the "
                            "file states for two named proteins; a pair "
                            "row the file states without a second protein "
                            "would be outside it, and the pinned files "
                            "state none.",
                        ),
                        Limitation(
                            "The file states each pair in both orders; "
                            "the relation states both orders as the file "
                            "states them, adds no reverse row and "
                            "performs no unordered deduplication.",
                        ),
                        Limitation(
                            "The full links file states the same pair set "
                            "and the same combined scores; the pairs are "
                            "stated here from the detailed file.",
                        ),
                        Limitation(
                            "The combined score is on the file's own "
                            "integer scale and is not a confidence "
                            "measure.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one pair order the file states; no "
                        "two rows share the declared key."
                    ),
                    Claim(
                        "Every row carries the declared 'string' source "
                        "label and the combined score the file states for "
                        "the pair."
                    ),
                ),
            ),
        ),
    )

    interaction_key = computed_field(
        concat(
            value_expression("string"),
            value_expression("|"),
            rows.shape.protein1,
            value_expression("|"),
            value_expression(""),
            value_expression("|"),
            rows.shape.protein2,
            value_expression("|"),
            value_expression(""),
        ),
        definition=FieldDefinition(
            "The declared interaction key: the declared source label, "
            "the two proteins as the file states them, and the empty "
            "role parts the file states nothing for, joined by vertical "
            "bars.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        value_expression("string"),
        definition=FieldDefinition(
            "The declared source label for the statements: the file "
            "states no source name of its own.",
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        rows.shape.protein1,
        definition=FieldDefinition(
            "The first protein's identity, as the file states it: an "
            "Ensembl protein identifier carrying the 9606 species tag.",
        ),
        meaning=Omitted,
    )
    interactor_a_id_source = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The identifier source the file names: the file states none, "
            "the species tag inside the identifier is all it states.",
        ),
        meaning=Omitted,
    )
    interactor_a_role = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The biological role for the first protein: the file states "
            "none.",
        ),
        meaning=Omitted,
    )
    interactor_a_taxon = computed_field(
        value_expression(None, logical_type=NullableType(INT)),
        definition=FieldDefinition(
            "The taxon of the first protein's organism: the file states "
            "no separate organism statement.",
        ),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        rows.shape.protein2.apply(drop_null_identity),
        definition=FieldDefinition(
            value=(
                "The second protein's identity, as the file states it: an "
                "Ensembl protein identifier carrying the 9606 species tag; "
                "a pair row the file states without one is outside this "
                "relation."
            ),
        ),
        meaning=Omitted,
    )
    interactor_b_id_source = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The identifier source the file names: the file states none, "
            "the species tag inside the identifier is all it states.",
        ),
        meaning=Omitted,
    )
    interactor_b_role = computed_field(
        value_expression(None, logical_type=NullableType(STR)),
        definition=FieldDefinition(
            "The biological role for the second protein: the file states "
            "none.",
        ),
        meaning=Omitted,
    )
    interactor_b_taxon = computed_field(
        value_expression(None, logical_type=NullableType(INT)),
        definition=FieldDefinition(
            "The taxon of the second protein's organism: the file states "
            "no separate organism statement.",
        ),
        meaning=Omitted,
    )
    pair_score = computed_field(
        score_as_number(rows.shape.combined_score),
        definition=FieldDefinition(
            "The combined score the file states for the pair, stated as "
            "a real number on the file's own integer scale.",
        ),
        meaning=Omitted,
    )