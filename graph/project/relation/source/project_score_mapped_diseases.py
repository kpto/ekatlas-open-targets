"""The disease-association entries the pinned ProjectScore file states."""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.project_score_mapped_diseases import (
    ProjectScoreMappedDiseases,
)


class ProjectScoreMappedDiseaseRows(SourceRelation[ProjectScoreMappedDiseases]):
    options = SourceRelationOptions(
        name="project_score_mapped_diseases",
        contract=Omitted,
    )

    cancer_type: Field[str] = field(
        name="cancerType",
        definition=FieldDefinition(
            value=(
                "The cancer type the file states for the association, in "
                "the file's own dotted text."
            ),
            null_meaning="The file states no cancer type for this row.",
        ),
        meaning=Omitted,
    )
    target_symbol: Field[str] = field(
        name="targetSymbol",
        definition=FieldDefinition(
            value="The gene symbol the file states for the association.",
            null_meaning="The file states no gene symbol for this row.",
        ),
        meaning=Omitted,
    )
    disease_name: Field[str] = field(
        name="diseaseName",
        definition=FieldDefinition(
            value="The disease name the file states for the association.",
            null_meaning="The file states no disease name for this row.",
        ),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        name="diseaseId",
        definition=FieldDefinition(
            value=(
                "The EFO disease identifier the file states for the "
                "association."
            ),
            null_meaning="The file states no disease identifier for this row.",
        ),
        meaning=Omitted,
    )
    target_id: Field[str] = field(
        name="targetId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the file states for the "
                "association."
            ),
            null_meaning="The file states no gene identifier for this row.",
        ),
        meaning=Omitted,
    )
    priority: Field[float] = field(
        name="PRIORITY",
        definition=FieldDefinition(
            value=(
                "The priority score the file states for the association, on "
                "the file's own scale."
            ),
            null_meaning=(
                "The file states no priority score for this row."
            ),
        ),
        meaning=Omitted,
    )