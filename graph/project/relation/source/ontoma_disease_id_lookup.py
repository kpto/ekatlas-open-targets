"""The normalised source disease identifiers the pinned OnToma lookup states."""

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

from project.asset.ontoma_disease_id_lookup import OntomaDiseaseIdLookupTable


class DiseaseIdResolution(Struct):
    entityId: Field[str] = field(
        name="entityId",
        definition=FieldDefinition(
            value=(
                "The disease CURIE the lookup resolves the source "
                "identifier to."
            ),
            null_meaning="The lookup states no disease CURIE for this entry.",
        ),
        meaning=Omitted,
    )
    entitySource: Field[str] = field(
        name="entitySource",
        definition=FieldDefinition(
            value=(
                "The kind of statement the lookup states for the resolution: "
                "the identifier itself, a cross-reference, or an obsolete "
                "cross-reference."
            ),
            null_meaning=(
                "The lookup states no source for this resolution entry."
            ),
        ),
        meaning=Omitted,
    )
    isAcronym: Field[bool] = field(
        name="isAcronym",
        definition=FieldDefinition(
            value=(
                "Whether the lookup flags the resolution as arising from an "
                "acronym."
            ),
            null_meaning=(
                "The lookup states no acronym flag for this resolution "
                "entry."
            ),
        ),
        meaning=Omitted,
    )
    isAllowlistedAcronym: Field[bool] = field(
        name="isAllowlistedAcronym",
        definition=FieldDefinition(
            value=(
                "Whether the lookup flags the acronym resolution as "
                "allowlisted."
            ),
            null_meaning=(
                "The lookup states no allowlist flag for this resolution "
                "entry."
            ),
        ),
        meaning=Omitted,
    )


class OntomaDiseaseIdLookup(
    SourceRelation[OntomaDiseaseIdLookupTable],
):
    options = SourceRelationOptions(
        name="ontoma_disease_id_lookup",
        contract=Omitted,
    )

    entityKind: Field[str] = field(
        name="entityKind",
        definition=FieldDefinition(
            value="The kind of entity the lookup row keys: an identifier.",
            null_meaning="The lookup states no entity kind for this row.",
        ),
        meaning=Omitted,
    )
    entityType: Field[str] = field(
        name="entityType",
        definition=FieldDefinition(
            value=(
                "The entity type the lookup row keys: a disease."
            ),
            null_meaning=(
                "The lookup states no entity type for this row."
            ),
        ),
        meaning=Omitted,
    )
    entityLabelNormalised: Field[str] = field(
        name="entityLabelNormalised",
        definition=FieldDefinition(
            value=(
                "The normalised source disease identifier the lookup keys "
                "the row by."
            ),
            null_meaning=(
                "The lookup states no normalised identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    entityIds: Field[Array[DiseaseIdResolution]] = field(
        name="entityIds",
        definition=FieldDefinition(
            value=(
                "The disease CURIEs the lookup resolves the normalised "
                "identifier to, each naming the source of the resolution."
            ),
            null_meaning=(
                "The lookup states no resolution for this identifier."
            ),
        ),
        meaning=Omitted,
    )
