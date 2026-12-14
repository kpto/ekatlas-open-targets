"""The pinned IMPC disease-model summary's statements, keyed by a declared composition."""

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

from project.relation.source.impc_disease_model_summaries import (
    ImpcDiseaseModelSummaryRows,
)

rows = ImpcDiseaseModelSummaryRows.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class ImpcEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="impc_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per model-disease similarity statement the "
                    "pinned IMPC disease-model summary file states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned IMPC disease-model summary's statements: "
                    "every mouse-model, gene and disease similarity the file "
                    "gives, with the average and maximum normalised similarity "
                    "and the genetic background and description the file "
                    "states for the model.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the model identifier, the disease identifier and "
                            "the marker identifier joined by vertical bars — "
                            "declared here, not an accession the source states."
                        ),
                        Limitation(
                            "The similarity scores are the file's own on its "
                            "0-100 scale (measured 0.0 to 100.0): the published "
                            "dataset drops models below a score cutoff, dedups "
                            "to the strongest model per gene-disease pair and "
                            "maps mouse genes to human genes; none of that is "
                            "re-run here, and this relation states every row "
                            "the file states."
                        ),
                        Limitation(
                            "The relation states mouse-model statements keyed "
                            "by MGI model and marker identifiers: no human "
                            "gene resolution is performed here, and nothing "
                            "here supplies a platform target identity."
                        ),
                        Limitation(
                            "The file states no model phenotypes and no "
                            "literature: the MGI report files that carry them "
                            "are not decodable by the engine's shipped readers, "
                            "and the published dataset's phenotype matching is "
                            "not re-run here."
                        ),
                        Limitation(
                            "The file states no direction of effect, on the "
                            "trait or on the target: nothing here supplies one."
                        ),
                        Limitation(
                            "The disease identifiers are the file's own "
                            "(OMIM, Orphanet and EFO forms as stated); no "
                            "disease-ontology mapping is performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one model-disease similarity statement "
                        "the pinned file states; no two rows share the model, "
                        "disease and marker composition."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.model_id.apply(
            concat,
            value_expression("|"),
            rows.shape.disease_id,
            value_expression("|"),
            rows.shape.marker_id,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the model identifier, the disease "
            "identifier and the marker identifier joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    model_id = computed_field(
        rows.shape.model_id,
        definition=FieldDefinition(
            "The model identifier the file states, composing the MGI "
            "accession with the model's allelic composition and stage.",
        ),
        meaning=Omitted,
    )
    model_genetic_background = computed_field(
        rows.shape.model_genetic_background,
        definition=FieldDefinition(
            "The genetic background the file states for the model.",
        ),
        meaning=Omitted,
    )
    model_description = computed_field(
        rows.shape.model_description,
        definition=FieldDefinition(
            "The model description the file states, in the file's own "
            "marked-up text.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition(
            "The disease identifier the file states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_term = computed_field(
        rows.shape.disease_term,
        definition=FieldDefinition(
            "The disease term the file states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_model_avg_norm = computed_field(
        rows.shape.disease_model_avg_norm,
        definition=FieldDefinition(
            "The normalised average similarity the file states for the "
            "model-disease pair, on the file's own 0-100 scale.",
        ),
        meaning=Omitted,
    )
    disease_model_max_norm = computed_field(
        rows.shape.disease_model_max_norm,
        definition=FieldDefinition(
            "The normalised maximum similarity the file states for the "
            "model-disease pair, on the file's own 0-100 scale.",
        ),
        meaning=Omitted,
    )
    marker_id = computed_field(
        rows.shape.marker_id,
        definition=FieldDefinition(
            "The MGI marker identifier the file states for the model's gene.",
        ),
        meaning=Omitted,
    )