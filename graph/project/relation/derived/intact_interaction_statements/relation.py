"""The interaction statements package's published relation."""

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
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.source.intact_interactors import IntactInteractors

rows = IntactInteractors.row_source()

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


class IntactInteractionStatements(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="intact_interaction_statements",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per interaction statement the pinned IntAct "
                    "export makes for two named interactors"
                ),
                identity=("interaction_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the interaction statements the pinned IntAct "
                    "export makes: for every statement the export carries "
                    "— labelled intact, reactome or signor inside the one "
                    "export — the two interactors as the export names "
                    "them, the identifier source, biological role and "
                    "taxon the export states for each, and the "
                    "interaction score the export gives the statement.",
                    limitations=(
                        Limitation(
                            "The export states no interaction identifier: "
                            "the key is the declared composition of the "
                            "source label, the first interactor's "
                            "identity, its stated role, the second "
                            "interactor's identity and its stated role, "
                            "joined by vertical bars — declared here, not "
                            "an accession the export states; a change to "
                            "any part names a different statement. The "
                            "release's xxhash64-over-key-columns "
                            "interactionId is not reproduced here.",
                        ),
                        Limitation(
                            "The 180 statements the export states without "
                            "a second interactor are outside this "
                            "relation: a statement naming no second "
                            "interactor names no interaction between two "
                            "molecules, and the second interactor's "
                            "identity carries the row filter that "
                            "excludes them.",
                        ),
                        Limitation(
                            "The export states both orders of a pair as "
                            "separate statements where they differ by "
                            "role; no reverse row is added and no "
                            "unordered deduplication is performed here — "
                            "counting these rows counts the export's "
                            "families as the export states them.",
                        ),
                        Limitation(
                            "The reactome and signor labels are source "
                            "values inside the one export, not separate "
                            "sources, and their statements carry no "
                            "score: the export states their score null.",
                        ),
                        Limitation(
                            "The interactor identities are the export's "
                            "own and heterogeneous — UniProtKB, "
                            "RNAcentral, Ensembl, GenBank and "
                            "source-internal identifiers; no identity "
                            "resolution is performed here, and "
                            "non-human interactors are stated as the "
                            "export states them.",
                        ),
                        Limitation(
                            "The score is the export's own, on the "
                            "export's scale, and is not a confidence "
                            "measure.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one interaction statement the export "
                        "makes for two named interactors; no two rows "
                        "share the declared key of their stated parts."
                    ),
                    Claim(
                        "Every row carries the source label the export "
                        "states for the statement."
                    ),
                ),
            ),
        ),
    )

    interaction_key = computed_field(
        concat(
            rows.shape.source_info.extract(
                lambda source: source.source_database,
            ),
            value_expression("|"),
            rows.shape.interactor_a.extract(lambda a: a.id),
            value_expression("|"),
            rows.shape.interactor_a.extract(lambda a: a.biological_role),
            value_expression("|"),
            rows.shape.interactor_b.extract(lambda b: b.id),
            value_expression("|"),
            rows.shape.interactor_b.extract(lambda b: b.biological_role),
        ),
        definition=FieldDefinition(
            "The declared interaction key: the source label, the first "
            "interactor's identity and role, the second interactor's "
            "identity and role, joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        rows.shape.source_info.extract(
            lambda source: source.source_database,
        ).alter_rows().drop_null(),
        definition=FieldDefinition(
            "The source label the export states for the statement: "
            "intact, reactome or signor.",
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        rows.shape.interactor_a.extract(lambda a: a.id),
        definition=FieldDefinition(
            "The first interactor's identity, as the export states it.",
        ),
        meaning=Omitted,
    )
    interactor_a_id_source = computed_field(
        rows.shape.interactor_a.extract(lambda a: a.id_source),
        definition=FieldDefinition(
            "The identifier source the export names for the first "
            "interactor.",
            null_meaning="The export names no identifier source.",
        ),
        meaning=Omitted,
    )
    interactor_a_role = computed_field(
        rows.shape.interactor_a.extract(lambda a: a.biological_role),
        definition=FieldDefinition(
            "The biological role the export states for the first "
            "interactor, in the export's own spelling.",
        ),
        meaning=Omitted,
    )
    interactor_a_taxon = computed_field(
        rows.shape.interactor_a.extract(lambda a: a.organism)
        .extract(lambda organism: organism.taxon_id),
        definition=FieldDefinition(
            "The taxon identifier the export states for the first "
            "interactor's organism.",
        ),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        rows.shape.interactor_b.extract(lambda b: b.id)
        .apply(drop_null_identity),
        definition=FieldDefinition(
            value=(
                "The second interactor's identity, as the export states "
                "it; a statement the export states without one is outside "
                "this relation."
            ),
        ),
        meaning=Omitted,
    )
    interactor_b_id_source = computed_field(
        rows.shape.interactor_b.extract(lambda b: b.id_source),
        definition=FieldDefinition(
            "The identifier source the export names for the second "
            "interactor.",
            null_meaning="The export names no identifier source.",
        ),
        meaning=Omitted,
    )
    interactor_b_role = computed_field(
        rows.shape.interactor_b.extract(lambda b: b.biological_role),
        definition=FieldDefinition(
            "The biological role the export states for the second "
            "interactor, in the export's own spelling.",
        ),
        meaning=Omitted,
    )
    interactor_b_taxon = computed_field(
        rows.shape.interactor_b.extract(lambda b: b.organism)
        .extract(lambda organism: organism.taxon_id),
        definition=FieldDefinition(
            "The taxon identifier the export states for the second "
            "interactor's organism.",
        ),
        meaning=Omitted,
    )
    pair_score = computed_field(
        rows.shape.interaction.extract(
            lambda interaction: interaction.interaction_score,
        ),
        definition=FieldDefinition(
            "The interaction score the export states for the statement.",
            null_meaning=(
                "The export states no score — the reactome and signor "
                "statements carry none."
            ),
        ),
        meaning=Omitted,
    )