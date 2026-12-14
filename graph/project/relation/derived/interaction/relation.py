"""The interaction relation: the two declared statement streams in one
relation."""

from typing import cast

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
    RowSource,
    computed_field,
)

from project.relation.derived.intact_interaction_statements.relation import (
    IntactInteractionStatements,
)
from project.relation.derived.string_interaction_statements.relation import (
    StringInteractionStatements,
)

statement_rows = IntactInteractionStatements.row_source().union(
    cast(
        RowSource[IntactInteractionStatements],
        StringInteractionStatements.row_source(),
    ),
)


class Interaction(DerivedRelation(statement_rows)):
    options = DerivedRelationOptions(
        name="interaction",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per interaction statement the pinned "
                    "sources make: one per statement the IntAct export "
                    "states for two named interactors and one per "
                    "protein pair order the STRING detailed links file "
                    "states"
                ),
                identity=("interaction_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the molecular interactions the pinned sources "
                    "assert: every interaction statement the IntAct "
                    "export makes — labelled intact, reactome or signor "
                    "inside the one export — and every pair order the "
                    "STRING detailed file states, each row naming the "
                    "source that states the interaction, the two "
                    "interactors as the source names them, the roles and "
                    "taxa where stated, and the score where stated.",
                    limitations=(
                        Limitation(
                            "The sources state no interaction identifier: "
                            "the key is the declared composition of the "
                            "source label, the first interactor's "
                            "identity and role, the second interactor's "
                            "identity and role, joined by vertical bars "
                            "— declared here, not an identifier the "
                            "sources state. The release's "
                            "xxhash64-over-key-columns interactionId is "
                            "not reproduced.",
                        ),
                        Limitation(
                            "Direction is stated, not resolved: the "
                            "export states both orders of a pair where "
                            "its statements differ by role, the STRING "
                            "file states each pair in both orders, and "
                            "no reverse row is added and no unordered "
                            "deduplication is performed here — counting "
                            "these rows counts each family as its source "
                            "states it. The release's asymmetric "
                            "reverse-duplication of the export's "
                            "families is not restated.",
                        ),
                        Limitation(
                            "The reactome and signor labels are source "
                            "values inside the one IntAct export, not "
                            "separate sources, and their statements carry "
                            "no score.",
                        ),
                        Limitation(
                            "The interactor identities are the sources' "
                            "own and heterogeneous — UniProtKB, "
                            "RNAcentral, Ensembl, GenBank and "
                            "source-internal identifiers in the export; "
                            "Ensembl protein identifiers with a species "
                            "tag in STRING. No identity resolution is "
                            "performed here: the release resolves "
                            "interactors to Ensembl genes through a "
                            "multi-source mapping this slice does not "
                            "re-run, and the difference is declared, not "
                            "reconciled.",
                        ),
                        Limitation(
                            "The 180 export statements stated without a "
                            "second interactor are outside the export "
                            "stream's statement relation: a statement "
                            "naming no second interactor names no "
                            "interaction between two molecules.",
                        ),
                        Limitation(
                            "The scores sit on the sources' own scales — "
                            "the export's decimal interaction score and "
                            "STRING's integer combined score — in one "
                            "column as stated, and are not confidence "
                            "measures.",
                        ),
                        Limitation(
                            "The release publishes 12,067,375 interaction "
                            "rows after resolving interactors to Ensembl "
                            "genes, dropping statements whose first "
                            "interactor maps to no target and duplicating "
                            "the export's families in reverse; this "
                            "relation states the sources' own statements, "
                            "and the coverage difference is declared, not "
                            "reconciled.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one interaction statement a pinned "
                        "source makes; no two rows share the declared key "
                        "of their stated parts."
                    ),
                    Claim(
                        "Every row names the source label that states the "
                        "interaction."
                    ),
                ),
            ),
        ),
    )

    interaction_key = computed_field(
        statement_rows.shape.interaction_key,
        definition=FieldDefinition(
            "The declared interaction key: the source label, the first "
            "interactor's identity and role, the second interactor's "
            "identity and role, joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        statement_rows.shape.source,
        definition=FieldDefinition(
            "The source label that states the interaction: intact, "
            "reactome or signor for the export's statements, the "
            "declared 'string' for the pairs.",
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        statement_rows.shape.interactor_a,
        definition=FieldDefinition(
            "The first interactor's identity, as the stating source "
            "names it.",
        ),
        meaning=Omitted,
    )
    interactor_a_id_source = computed_field(
        statement_rows.shape.interactor_a_id_source,
        definition=FieldDefinition(
            "The identifier source the export names for the first "
            "interactor; STRING names none.",
        ),
        meaning=Omitted,
    )
    interactor_a_role = computed_field(
        statement_rows.shape.interactor_a_role,
        definition=FieldDefinition(
            "The biological role the export states for the first "
            "interactor; STRING states none.",
        ),
        meaning=Omitted,
    )
    interactor_a_taxon = computed_field(
        statement_rows.shape.interactor_a_taxon,
        definition=FieldDefinition(
            "The taxon the export states for the first interactor's "
            "organism; STRING states no separate organism statement.",
        ),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        statement_rows.shape.interactor_b,
        definition=FieldDefinition(
            "The second interactor's identity, as the stating source "
            "names it; the sources state no statement or pair row without "
            "one.",
        ),
        meaning=Omitted,
    )
    interactor_b_id_source = computed_field(
        statement_rows.shape.interactor_b_id_source,
        definition=FieldDefinition(
            "The identifier source the export names for the second "
            "interactor; STRING names none.",
        ),
        meaning=Omitted,
    )
    interactor_b_role = computed_field(
        statement_rows.shape.interactor_b_role,
        definition=FieldDefinition(
            "The biological role the export states for the second "
            "interactor; STRING states none.",
        ),
        meaning=Omitted,
    )
    interactor_b_taxon = computed_field(
        statement_rows.shape.interactor_b_taxon,
        definition=FieldDefinition(
            "The taxon the export states for the second interactor's "
            "organism; STRING states no separate organism statement.",
        ),
        meaning=Omitted,
    )
    pair_score = computed_field(
        statement_rows.shape.pair_score,
        definition=FieldDefinition(
            "The score the stating source gives the interaction: the "
            "export's interaction score or STRING's combined score.",
            null_meaning=(
                "The stating source gives no score — the export's "
                "reactome and signor statements carry none."
            ),
        ),
        meaning=Omitted,
    )