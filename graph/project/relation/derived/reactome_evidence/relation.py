"""The pinned Reactome file's curated statements, keyed by a declared composition."""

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

from project.relation.source.reactome_evidence_rows import (
    ReactomeEvidenceRows,
)

rows = ReactomeEvidenceRows.row_source()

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


class ReactomeEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="reactome_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per curated statement the pinned Reactome "
                    "file states for a protein, a disease and a reaction"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned Reactome file's curated "
                    "reaction-disease evidence: every statement the file "
                    "gives for a protein, a disease and a reaction — the "
                    "target modulation, the cited publications, the "
                    "pathway list and the free-text variant descriptions "
                    "the file gives each statement.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the "
                            "evidence key is the composition this relation "
                            "declares — the protein accession, mapped "
                            "disease identifier, source disease identifier, "
                            "reaction identifier and target modulation "
                            "joined by vertical bars — declared here, not "
                            "an accession the source states."
                        ),
                        Limitation(
                            "Measured on the pinned file, the composition "
                            "names all 11,492 rows distinctly; 52 pairs of "
                            "rows share the four-part composition without "
                            "the target modulation and are distinguished "
                            "only by the modulation the curation states, "
                            "so the modulation is part of the identity."
                        ),
                        Limitation(
                            "The release's own identity additionally "
                            "includes the free-text variant-description "
                            "list in its array order; this composition "
                            "excludes that list, and on this pinned file "
                            "no two rows share the composition, so the "
                            "excluded list changes no identity here."
                        ),
                        Limitation(
                            "The file states no score: any ranking score "
                            "for these statements is policy the file does "
                            "not state, and this relation declares none."
                        ),
                        Limitation(
                            "The file states no direction of effect, on "
                            "the trait or on the target: nothing here "
                            "supplies one, and the target modulation's "
                            "vocabulary is the curation's own prose."
                        ),
                        Limitation(
                            "The mapped disease identifier column mixes "
                            "five namespaces in one column (EFO, Orphanet, "
                            "DOID, MONDO, HP); resolving them to a single "
                            "disease identity is a mapping this relation "
                            "does not perform."
                        ),
                        Limitation(
                            "The cited publications are absent from 215 "
                            "rows and the free-text variant descriptions "
                            "from 10,130 rows; both are collected sets "
                            "over the statement, not part of its identity."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curated statement the pinned file "
                        "states for a protein, a disease and a reaction; no "
                        "two rows share the declared composition."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.target_from_source_id.apply(
            concat,
            value_expression("|"),
            rows.shape.disease_from_source_mapped_id,
            value_expression("|"),
            rows.shape.disease_from_source_id,
            value_expression("|"),
            rows.shape.reaction_id,
            value_expression("|"),
            rows.shape.target_modulation,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the protein accession, mapped "
            "disease identifier, source disease identifier, reaction "
            "identifier and target modulation joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource label the file states for the statement.",
        ),
        meaning=Omitted,
    )
    datatype_id = computed_field(
        rows.shape.datatype_id,
        definition=FieldDefinition(
            "The datatype the file states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source = computed_field(
        rows.shape.disease_from_source,
        definition=FieldDefinition(
            "The disease label the curation states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source_id = computed_field(
        rows.shape.disease_from_source_id,
        definition=FieldDefinition(
            "The source disease identifier the curation states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id = computed_field(
        rows.shape.disease_from_source_mapped_id,
        definition=FieldDefinition(
            "The mapped disease identifier the file states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        rows.shape.literature,
        definition=FieldDefinition(
            "The publication identifiers the curation cites for the "
            "statement, as its own list.",
        ),
        meaning=Omitted,
    )
    pathways = computed_field(
        rows.shape.pathways,
        definition=FieldDefinition(
            "The Reactome pathways the curation states for the statement, "
            "as its own list of identifier-name pairs.",
        ),
        meaning=Omitted,
    )
    reaction_id = computed_field(
        rows.shape.reaction_id,
        definition=FieldDefinition(
            "The Reactome reaction identifier the curation states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    reaction_name = computed_field(
        rows.shape.reaction_name,
        definition=FieldDefinition(
            "The reaction name the curation states for the statement.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The UniProt accession the curation states for the target "
            "protein.",
        ),
        meaning=Omitted,
    )
    target_modulation = computed_field(
        rows.shape.target_modulation,
        definition=FieldDefinition(
            "The target modulation the curation states for the statement.",
        ),
        meaning=Omitted,
    )
    variant_aminoacid_descriptions = computed_field(
        rows.shape.variant_aminoacid_descriptions,
        definition=FieldDefinition(
            "The free-text amino-acid variant descriptions the curation "
            "states for the statement, as its own list.",
        ),
        meaning=Omitted,
    )
