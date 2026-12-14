"""The model-disease similarity statements the pinned IMPC file states."""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.impc_disease_model_summaries import (
    ImpcDiseaseModelSummaries,
)


class ImpcDiseaseModelSummaryRows(
    SourceRelation[ImpcDiseaseModelSummaries]
):
    options = SourceRelationOptions(
        name="impc_disease_model_summary_rows",
        contract=Omitted,
    )

    model_id: Field[str] = field(
        name="model_id",
        definition=FieldDefinition(
            value=(
                "The model identifier the file states, composing the MGI "
                "accession with the model's allelic composition and stage."
            ),
            null_meaning="The file states no model identifier for this row.",
        ),
        meaning=Omitted,
    )
    model_genetic_background: Field[str] = field(
        name="model_genetic_background",
        definition=FieldDefinition(
            value=(
                "The genetic background the file states for the model."
            ),
            null_meaning=(
                "The file states no genetic background for this row."
            ),
        ),
        meaning=Omitted,
    )
    model_description: Field[str] = field(
        name="model_description",
        definition=FieldDefinition(
            value=(
                "The model description the file states, in the file's own "
                "marked-up text."
            ),
            null_meaning=(
                "The file states no model description for this row."
            ),
        ),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        name="disease_id",
        definition=FieldDefinition(
            value=(
                "The disease identifier the file states for the statement."
            ),
            null_meaning="The file states no disease identifier for this row.",
        ),
        meaning=Omitted,
    )
    disease_term: Field[str] = field(
        name="disease_term",
        definition=FieldDefinition(
            value="The disease term the file states for the statement.",
            null_meaning="The file states no disease term for this row.",
        ),
        meaning=Omitted,
    )
    disease_model_avg_norm: Field[float] = field(
        name="disease_model_avg_norm",
        definition=FieldDefinition(
            value=(
                "The normalised average similarity the file states for the "
                "model-disease pair, on the file's own 0-100 scale."
            ),
            null_meaning=(
                "The file states no average similarity for this row."
            ),
        ),
        meaning=Omitted,
    )
    disease_model_max_norm: Field[float] = field(
        name="disease_model_max_norm",
        definition=FieldDefinition(
            value=(
                "The normalised maximum similarity the file states for the "
                "model-disease pair, on the file's own 0-100 scale."
            ),
            null_meaning=(
                "The file states no maximum similarity for this row."
            ),
        ),
        meaning=Omitted,
    )
    marker_id: Field[str] = field(
        name="marker_id",
        definition=FieldDefinition(
            value=(
                "The MGI marker identifier the file states for the model's "
                "gene."
            ),
            null_meaning="The file states no marker identifier for this row.",
        ),
        meaning=Omitted,
    )