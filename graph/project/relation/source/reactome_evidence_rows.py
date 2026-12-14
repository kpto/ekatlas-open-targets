"""The curated reaction-disease evidence rows the pinned Reactome file states.

The file states no row identity, so this relation states no contract; the
evidence relation that declares the composition it keys on carries the
contract.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.reactome_evidence import ReactomeEvidence


class ReactomePathway(Struct):
    pathway_id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value="The Reactome pathway identifier the row states.",
            null_meaning="The row states no pathway identifier.",
        ),
        meaning=Omitted,
    )
    pathway_name: Field[str] = field(
        name="name",
        definition=FieldDefinition(
            value="The pathway name the row states.",
            null_meaning="The row states no pathway name.",
        ),
        meaning=Omitted,
    )


class ReactomeEvidenceRows(SourceRelation[ReactomeEvidence]):
    options = SourceRelationOptions(
        name="reactome_evidence_rows",
        contract=Omitted,
    )

    datasource_id: Field[str] = field(
        name="datasourceId",
        definition=FieldDefinition(
            value=(
                "The datasource label the file states for the row; every "
                "stated row carries the same label."
            ),
            null_meaning="The file states no datasource label for this row.",
        ),
        meaning=Omitted,
    )
    datatype_id: Field[str] = field(
        name="datatypeId",
        definition=FieldDefinition(
            value=(
                "The datatype the file states for the row; every stated row "
                "carries the same datatype."
            ),
            null_meaning="The file states no datatype for this row.",
        ),
        meaning=Omitted,
    )
    disease_from_source: Field[str] = field(
        name="diseaseFromSource",
        definition=FieldDefinition(
            value=(
                "The disease label the curation states for the statement; "
                "the pinned file states 264 distinct labels."
            ),
            null_meaning=(
                "The curation states no disease label for this row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source_id: Field[str] = field(
        name="diseaseFromSourceId",
        definition=FieldDefinition(
            value=(
                "The disease identifier the curation states as its own "
                "source identifier; stated rows use the DOID namespace."
            ),
            null_meaning=(
                "The curation states no source disease identifier for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id: Field[str] = field(
        name="diseaseFromSourceMappedId",
        definition=FieldDefinition(
            value=(
                "The mapped disease identifier the file states for the "
                "statement; the pinned file mixes five namespaces in this "
                "one column: EFO (9,704 rows), Orphanet (895), DOID (511), "
                "MONDO (333) and HP (49)."
            ),
            null_meaning=(
                "The file states no mapped identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    literature: Field[Array[str]] = field(
        name="literature",
        definition=FieldDefinition(
            value=(
                "The publication identifiers the curation cites for the "
                "statement, as its own list."
            ),
            null_meaning=(
                "The curation cites no publication for this row."
            ),
        ),
        meaning=Omitted,
    )
    pathways: Field[Array[ReactomePathway]] = field(
        name="pathways",
        definition=FieldDefinition(
            value=(
                "The Reactome pathways the curation states for the "
                "statement, as its own list of identifier-name pairs; every "
                "stated row carries at least one."
            ),
            null_meaning="The curation states no pathway for this row.",
        ),
        meaning=Omitted,
    )
    reaction_id: Field[str] = field(
        name="reactionId",
        definition=FieldDefinition(
            value=(
                "The Reactome reaction identifier the curation states for "
                "the statement."
            ),
            null_meaning="The curation states no reaction identifier.",
        ),
        meaning=Omitted,
    )
    reaction_name: Field[str] = field(
        name="reactionName",
        definition=FieldDefinition(
            value="The reaction name the curation states for the statement.",
            null_meaning="The curation states no reaction name.",
        ),
        meaning=Omitted,
    )
    target_from_source_id: Field[str] = field(
        name="targetFromSourceId",
        definition=FieldDefinition(
            value=(
                "The UniProt accession the curation states for the target "
                "protein."
            ),
            null_meaning="The curation states no target accession.",
        ),
        meaning=Omitted,
    )
    target_modulation: Field[str] = field(
        name="targetModulation",
        definition=FieldDefinition(
            value=(
                "The target modulation the curation states for the "
                "statement, in its own prose vocabulary: 'up_or_down', "
                "'gain_of_function', 'loss_of_function', "
                "'partial_loss_of_function' or "
                "'increased_translational_product_level'."
            ),
            null_meaning=(
                "The curation states no target modulation for this row."
            ),
        ),
        meaning=Omitted,
    )
    variant_aminoacid_descriptions: Field[Array[str]] = field(
        name="variantAminoacidDescriptions",
        definition=FieldDefinition(
            value=(
                "The free-text amino-acid variant descriptions the "
                "curation states for the statement, as its own list; the "
                "descriptions are curation prose, not a controlled "
                "vocabulary."
            ),
            null_meaning=(
                "The curation states no amino-acid variant description for "
                "this row."
            ),
        ),
        meaning=Omitted,
    )
