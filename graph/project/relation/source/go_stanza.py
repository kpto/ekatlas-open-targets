"""The stanzas the pinned Gene Ontology OBO file states."""

from ekatlas import (
    Array,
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
    Struct,
    field,
)

from project.asset.go import Go


class GoRelationship(Struct):
    tag: Field[str] = field(
        definition=FieldDefinition(
            "The relationship line's own tag, as the file states it: "
            "'is_a', 'relationship', 'disjoint_from', 'intersection_of', "
            "'consider', 'replaced_by' or the property-definition tags.",
        ),
        meaning=Omitted,
    )
    value: Field[str] = field(
        definition=FieldDefinition(
            "The line's value as the file states it after the tag's "
            "colon — the object identifier, or the predicate and object "
            "together on a 'relationship' line — unparsed.",
        ),
        meaning=Omitted,
    )
    comment: Field[str] = field(
        definition=FieldDefinition(
            "The display comment the line states after '!', where it "
            "states one.",
        ),
        meaning=Omitted,
    )


class GoStanza(SourceRelation[Go]):
    options = SourceRelationOptions(
        name="go_stanza",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per stanza the pinned Gene Ontology file "
                    "states — a [Term] stanza or a [Typedef] stanza"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Gene Ontology's stanzas exactly as the "
                    "pinned file declares them — the raw material of the "
                    "platform's function-and-process vocabulary.",
                    limitations=(
                        Limitation(
                            "The file's scalar metadata tags that are not "
                            "declared as fields here — definitions, "
                            "synonyms, comments, subsets, cross-"
                            "references, creation dates, creators and "
                            "property values — back no field; the "
                            "release's published dataset publishes none "
                            "of them either."
                        ),
                        Limitation(
                            "The relationship field keeps each remaining "
                            "tag line as the file states it — tag, value "
                            "and display comment — and restates no "
                            "ontology interpretation: the release's parse "
                            "reads named relationship columns from these "
                            "lines, and its ancestors and descendants are "
                            "computed over them under a same-namespace "
                            "policy."
                        ),
                        Limitation(
                            "The file's header metadata backs no field, "
                            "and a replaced_by pointer — stated for "
                            "2,232 lines, measured — rides in the "
                            "relationship lines, which no field here "
                            "promotes to an identity migration."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The file states 48,340 term stanzas and 11 "
                        "property-definition stanzas; every stanza states "
                        "its own identifier, and no identifier is stated "
                        "twice, measured."
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition(
            value="The stanza's own identifier as the file states it: a "
            "GO identifier on a term, a property name on a definition.",
            null_meaning=(
                "The file states no identifier for this stanza; the "
                "decoder fails rather than publish one."
            ),
        ),
        meaning=Omitted,
    )
    label: Field[str] = field(
        name="name",
        definition=FieldDefinition(
            value="The stanza's label as the file states it.",
            null_meaning="The file states no label for this stanza.",
        ),
        meaning=Omitted,
    )
    namespace: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The stanza's namespace as the file states it: the GO "
                "aspect on a term, the ontology's scope on a definition."
            ),
            null_meaning="The file states no namespace for this stanza.",
        ),
        meaning=Omitted,
    )
    kind: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The stanza's own type tag as the file opens it: 'Term' "
                "or 'Typedef'."
            ),
            null_meaning=(
                "The file opens the stanza without a type tag; the "
                "decoder fails rather than guess one."
            ),
        ),
        meaning=Omitted,
    )
    obsolete: Field[bool] = field(
        name="is_obsolete",
        definition=FieldDefinition(
            value=(
                "Whether the file states the stanza obsolete; the file "
                "states 'true' for the 10,248 obsolete terms, measured."
            ),
            null_meaning=(
                "The file states no obsolescence for this stanza."
            ),
        ),
        meaning=Omitted,
    )
    alt_ids: Field[Array[str]] = field(
        name="alt_id",
        definition=FieldDefinition(
            value=(
                "The alternative identifiers the file states for the "
                "stanza, as many lines as the stanza states; an empty "
                "list where the file states none."
            ),
            null_meaning=(
                "The file states no alternative-identifier list for this "
                "stanza."
            ),
        ),
        meaning=Omitted,
    )
    relationships: Field[Array[GoRelationship]] = field(
        definition=FieldDefinition(
            value=(
                "Every tag line of the stanza that is not one of the "
                "file's scalar metadata tags, in the order the stanza "
                "states them: the tag, the value as stated, and the "
                "display comment after '!' where the line states one."
            ),
            null_meaning=(
                "The file states no relationship lines for this stanza."
            ),
        ),
        meaning=Omitted,
    )