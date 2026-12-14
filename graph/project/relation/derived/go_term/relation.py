"""The Gene Ontology terms the pinned file states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.source.go_stanza import GoStanza

go_term_rows = GoStanza.row_source().where(
    lambda stanza: stanza.kind.alter_rows().drop_null().equals("Term")
)


class GoTerm(DerivedRelation(go_term_rows)):
    options = DerivedRelationOptions(
        name="go_term",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per term stanza the pinned Gene Ontology "
                    "file states — the file's property definitions are "
                    "outside this relation"
                ),
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Gene Ontology's terms as the pinned file "
                    "states them: every term stanza the file states, "
                    "obsolete terms kept with the file's own flag, exactly "
                    "as the release's reference index keeps them — the "
                    "platform's function-and-process vocabulary.",
                    limitations=(
                        Limitation(
                            "The release's published dataset adds, over "
                            "these terms, alternative identifiers, five "
                            "named relationship columns read from the "
                            "file's relationship lines, and computed "
                            "ancestors and descendants over the "
                            "is_a and part_of structure restricted to "
                            "same-namespace endpoint pairs; this relation "
                            "publishes the terms' own stated fields, the "
                            "file's relationship lines stay in go_stanza, "
                            "and no closure is derived here."
                        ),
                        Limitation(
                            "The 10,248 obsolete terms the file states are "
                            "kept as terms with the file's flag, as the "
                            "release's index keeps them; the file's "
                            "replaced_by pointers — which the release "
                            "does not publish either — back no identity "
                            "migration here."
                        ),
                        Limitation(
                            "The relation states no annotation: which gene "
                            "a term describes is the annotation files' "
                            "statement, not this file's, and no gene-to-"
                            "term link is derived here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one term stanza of the pinned file; "
                        "no two rows share one term identifier.",
                    ),
                    Claim(
                        "Every row states its own GO identifier and the "
                        "namespace the file gives the term.",
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        go_term_rows.shape.id,
        definition=FieldDefinition(
            "The term's GO identifier as the file states it.",
        ),
        meaning=Omitted,
    )
    label = computed_field(
        go_term_rows.shape.label,
        definition=FieldDefinition(
            "The term's label as the file states it.",
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        go_term_rows.shape.namespace,
        definition=FieldDefinition(
            "The term's namespace as the file states it: biological "
            "process, molecular function or cellular component.",
        ),
        meaning=Omitted,
    )
    obsolete = computed_field(
        go_term_rows.shape.obsolete,
        definition=FieldDefinition(
            "Whether the file states the term obsolete.",
        ),
        meaning=Omitted,
    )