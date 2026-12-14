"""The interaction statements the pinned IntAct export makes.

The export states no row identity of its own, so this relation states no
contract; the relations that declare the compositions it keys on carry the
contracts.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Nullable,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.interaction_intact import InteractionIntact


class IntactOrganismStruct(Struct):
    taxon_id: Field[int] = field(name="taxon_id", meaning=Omitted)
    mnemonic: Field[str] = field(name="mnemonic", meaning=Omitted)
    scientific_name: Field[str] = field(name="scientific_name", meaning=Omitted)


class IntactInteractorTypeStruct(Struct):
    mi_identifier: Field[str] = field(name="mi_identifier", meaning=Omitted)
    short_name: Field[str] = field(name="short_name", meaning=Omitted)


class IntactInteractorStruct(Struct):
    organism: Field[IntactOrganismStruct] = field(
        name="organism", meaning=Omitted,
    )
    id_source: Field[str] = field(name="id_source", meaning=Omitted)
    id: Field[str] = field(name="id", meaning=Omitted)
    interactor_type: Field[IntactInteractorTypeStruct] = field(
        name="type", meaning=Omitted,
    )
    biological_role: Field[str] = field(
        name="biological_role", meaning=Omitted,
    )


class IntactSourceInfoStruct(Struct):
    database_version: Field[str] = field(
        name="database_version", meaning=Omitted,
    )
    source_database: Field[str] = field(
        name="source_database", meaning=Omitted,
    )


class IntactDetectionMethodStruct(Struct):
    mi_identifier: Field[str] = field(name="mi_identifier", meaning=Omitted)
    short_name: Field[str] = field(name="short_name", meaning=Omitted)


class IntactHostOrganismTissueStruct(Struct):
    full_name: Field[str] = field(name="full_name", meaning=Omitted)
    short_name: Field[str] = field(name="short_name", meaning=Omitted)
    xrefs: Field[Array[Nullable[str]]] = field(
        name="xrefs", meaning=Omitted,
    )


class IntactInteractionEvidenceStruct(Struct):
    host_organism_tax_id: Field[int] = field(
        name="host_organism_tax_id", meaning=Omitted,
    )
    interaction_type_mi_identifier: Field[str] = field(
        name="interaction_type_mi_identifier", meaning=Omitted,
    )
    expansion_method_short_name: Field[str] = field(
        name="expansion_method_short_name", meaning=Omitted,
    )
    host_organism_scientific_name: Field[str] = field(
        name="host_organism_scientific_name", meaning=Omitted,
    )
    host_organism_tissue: Field[IntactHostOrganismTissueStruct] = field(
        name="host_organism_tissue", meaning=Omitted,
    )
    pubmed_id: Field[str] = field(name="pubmed_id", meaning=Omitted)
    participant_detection_method_b: Field[
        Array[Nullable[IntactDetectionMethodStruct]]
    ] = field(name="participant_detection_method_B", meaning=Omitted)
    interaction_detection_method_mi_identifier: Field[str] = field(
        name="interaction_detection_method_mi_identifier", meaning=Omitted,
    )
    interaction_detection_method_short_name: Field[str] = field(
        name="interaction_detection_method_short_name", meaning=Omitted,
    )
    participant_detection_method_a: Field[
        Array[Nullable[IntactDetectionMethodStruct]]
    ] = field(name="participant_detection_method_A", meaning=Omitted)
    expansion_method_mi_identifier: Field[str] = field(
        name="expansion_method_mi_identifier", meaning=Omitted,
    )
    interaction_identifier: Field[str] = field(
        name="interaction_identifier", meaning=Omitted,
    )
    interaction_type_short_name: Field[str] = field(
        name="interaction_type_short_name", meaning=Omitted,
    )


class IntactInteractionStruct(Struct):
    evidence: Field[Array[Nullable[IntactInteractionEvidenceStruct]]] = (
        field(name="evidence", meaning=Omitted)
    )
    interaction_score: Field[float] = field(
        name="interaction_score", meaning=Omitted,
    )


class IntactInteractors(SourceRelation[InteractionIntact]):
    options = SourceRelationOptions(
        name="intact_interactors",
        contract=Omitted,
    )

    interactor_a: Field[IntactInteractorStruct] = field(
        name="interactorA",
        definition=FieldDefinition(
            value=(
                "The export's first interactor: its identifier, the "
                "identifier source it names, its biological role and its "
                "organism, as the statement states them."
            ),
            null_meaning="The export states no first interactor.",
        ),
        meaning=Omitted,
    )
    interactor_b: Field[IntactInteractorStruct] = field(
        name="interactorB",
        definition=FieldDefinition(
            value=(
                "The export's second interactor: its identifier, the "
                "identifier source it names, its biological role and its "
                "organism, as the statement states them."
            ),
            null_meaning=(
                "The export states no second interactor for this "
                "statement."
            ),
        ),
        meaning=Omitted,
    )
    source_info: Field[IntactSourceInfoStruct] = field(
        name="source_info",
        definition=FieldDefinition(
            value=(
                "The source the export labels the statement with and the "
                "database version that label carries."
            ),
            null_meaning="The export states no source label.",
        ),
        meaning=Omitted,
    )
    interaction: Field[IntactInteractionStruct] = field(
        name="interaction",
        definition=FieldDefinition(
            value=(
                "The statement's interaction: its score and the evidence "
                "entries the export nests in the statement."
            ),
            null_meaning="The export states no interaction part.",
        ),
        meaning=Omitted,
    )