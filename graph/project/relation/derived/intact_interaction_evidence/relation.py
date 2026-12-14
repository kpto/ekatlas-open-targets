"""The IntAct evidence relation's published relation."""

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

from project.relation.derived.intact_interaction_evidence._stage import (
    IntactEvidenceRows,
)

rows = IntactEvidenceRows.row_source()


class IntactInteractionEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="intact_interaction_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per evidence entry the pinned IntAct export "
                    "states for a statement that names both of its "
                    "interactors, with the statement that nests it"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the evidence entries the pinned IntAct export "
                    "nests in its interaction statements: for every "
                    "entry, the statement's source label and database "
                    "version, the two interactors the export names, and "
                    "the entry's detection method with its MI identifier, "
                    "interaction type, expansion method, publication, "
                    "EBI interaction identifier and host organism, as "
                    "the export states them.",
                    limitations=(
                        Limitation(
                            "The export states no evidence-entry "
                            "identifier: the key is the declared "
                            "composition of the source label, the two "
                            "interactor identities, the stated EBI "
                            "interaction identifier, the detection method "
                            "and the publication, joined by vertical bars "
                            "with an absent publication stated empty — "
                            "declared here, not an identifier the export "
                            "states. The EBI identifier repeats across "
                            "entries, so identically-stated entries "
                            "share one key: 558 entries in the pinned "
                            "export share their key with another entry.",
                        ),
                        Limitation(
                            "The 309 entries the export states without a "
                            "second interactor identity are outside this "
                            "relation: the second interactor's identity "
                            "carries the row filter that excludes them.",
                        ),
                        Limitation(
                            "The reactome and signor labels are source "
                            "values inside the one export, not separate "
                            "sources; their entries carry no score, and "
                            "the score column repeats the statement's "
                            "interaction score on every entry.",
                        ),
                        Limitation(
                            "The export's participant-level detection "
                            "methods and the host-organism tissue "
                            "sub-record are not restated here; the "
                            "interaction-level detection method and the "
                            "host organism's name and taxon are.",
                        ),
                        Limitation(
                            "Non-human statements' entries are stated as "
                            "the export states them; no human scoping is "
                            "performed here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one evidence entry nested in one "
                        "export statement that names both interactors, "
                        "carrying the statement's interactor identities "
                        "and the entry's stated fields."
                    ),
                    Claim(
                        "The export states no per-entry score; the score "
                        "column carries the statement's interaction "
                        "score where the export states one."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.evidence_key,
        definition=FieldDefinition(
            "The declared evidence key: the source label, the two "
            "interactor identities, the stated EBI interaction "
            "identifier, the detection method and the publication, joined "
            "by vertical bars.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        rows.shape.source,
        definition=FieldDefinition(
            "The source label the export states for the nesting "
            "statement: intact, reactome or signor.",
        ),
        meaning=Omitted,
    )
    database_version = computed_field(
        rows.shape.database_version,
        definition=FieldDefinition(
            "The database version the export states for the source "
            "label.",
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        rows.shape.interactor_a,
        definition=FieldDefinition(
            "The first interactor's identity, as the export states it.",
        ),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        rows.shape.interactor_b,
        definition=FieldDefinition(
            value=(
                "The second interactor's identity, as the export states "
                "it; entries the export states without one are outside "
                "this relation."
            ),
        ),
        meaning=Omitted,
    )
    pair_score = computed_field(
        rows.shape.pair_score,
        definition=FieldDefinition(
            "The interaction score the export states for the nesting "
            "statement.",
            null_meaning=(
                "The export states no score — the reactome and signor "
                "statements carry none."
            ),
        ),
        meaning=Omitted,
    )
    evidence_score = computed_field(
        rows.shape.evidence_score,
        definition=FieldDefinition(
            "A per-entry score: the export states none for its evidence "
            "entries.",
        ),
        meaning=Omitted,
    )
    detection_method = computed_field(
        rows.shape.detection_method,
        definition=FieldDefinition(
            "The interaction detection method the export states for the "
            "entry, in the export's own spelling.",
        ),
        meaning=Omitted,
    )
    detection_method_mi = computed_field(
        rows.shape.detection_method_mi,
        definition=FieldDefinition(
            "The MI identifier the export states for the detection "
            "method.",
        ),
        meaning=Omitted,
    )
    pubmed_id = computed_field(
        rows.shape.pubmed_id,
        definition=FieldDefinition(
            "The publication the export states for the entry.",
            null_meaning="The export states no publication.",
        ),
        meaning=Omitted,
    )
    interaction_identifier = computed_field(
        rows.shape.interaction_identifier,
        definition=FieldDefinition(
            "The EBI interaction identifier the export states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    expansion_method_mi = computed_field(
        rows.shape.expansion_method_mi,
        definition=FieldDefinition(
            "The MI identifier the export states for the entry's "
            "expansion method.",
            null_meaning="The export states no expansion method.",
        ),
        meaning=Omitted,
    )
    expansion_method = computed_field(
        rows.shape.expansion_method,
        definition=FieldDefinition(
            "The expansion method the export states for the entry, in "
            "the export's own spelling.",
            null_meaning="The export states no expansion method.",
        ),
        meaning=Omitted,
    )
    host_organism_tax_id = computed_field(
        rows.shape.host_organism_tax_id,
        definition=FieldDefinition(
            "The taxon identifier the export states for the entry's host "
            "organism.",
        ),
        meaning=Omitted,
    )
    host_organism = computed_field(
        rows.shape.host_organism,
        definition=FieldDefinition(
            "The scientific name the export states for the entry's host "
            "organism.",
        ),
        meaning=Omitted,
    )
    interaction_type_mi = computed_field(
        rows.shape.interaction_type_mi,
        definition=FieldDefinition(
            "The MI identifier the export states for the entry's "
            "interaction type.",
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        rows.shape.interaction_type,
        definition=FieldDefinition(
            "The interaction type the export states for the entry, in "
            "the export's own spelling.",
        ),
        meaning=Omitted,
    )