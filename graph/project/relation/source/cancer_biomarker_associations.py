"""The biomarker associations the pinned cancer biomarker file states.

The file states no row identifier of its own, so this relation states no
contract; the evidence relation that declares the composition it keys on
carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.cancer_biomarker_associations import (
    CancerBiomarkerAssociations,
)


class CancerBiomarkerAssociationRows(
    SourceRelation[CancerBiomarkerAssociations]
):
    options = SourceRelationOptions(
        name="cancer_biomarker_associations",
        contract=Omitted,
    )

    alteration: Field[str] = field(
        name="Alteration",
        definition=FieldDefinition(
            value=(
                "The alteration the file states for the association, as the "
                "file's own text."
            ),
            null_meaning="The file states no alteration for this row.",
        ),
        meaning=Omitted,
    )
    alteration_type: Field[str] = field(
        name="AlterationType",
        definition=FieldDefinition(
            value="The alteration type the file states for the association.",
            null_meaning=(
                "The file states no alteration type for this row."
            ),
        ),
        meaning=Omitted,
    )
    assay_type: Field[str] = field(
        name="AssayType",
        definition=FieldDefinition(
            value="The assay type the file states for the association.",
            null_meaning="The file states no assay type for this row.",
        ),
        meaning=Omitted,
    )
    association: Field[str] = field(
        name="Association",
        definition=FieldDefinition(
            value=(
                "The association category the file states for the "
                "association, in the file's own vocabulary."
            ),
            null_meaning=(
                "The file states no association category for this row."
            ),
        ),
        meaning=Omitted,
    )
    biomarker: Field[str] = field(
        name="Biomarker",
        definition=FieldDefinition(
            value="The biomarker name the file states for the association.",
            null_meaning="The file states no biomarker for this row.",
        ),
        meaning=Omitted,
    )
    comments: Field[str] = field(
        name="Comments",
        definition=FieldDefinition(
            value="The comments the file states for the association.",
            null_meaning="The file states no comments for this row.",
        ),
        meaning=Omitted,
    )
    curation_date: Field[str] = field(
        name="CurationDate",
        definition=FieldDefinition(
            value=(
                "The curation date the file states for the association, as "
                "the file's own text."
            ),
            null_meaning="The file states no curation date for this row.",
        ),
        meaning=Omitted,
    )
    curator: Field[str] = field(
        name="Curator",
        definition=FieldDefinition(
            value="The curators the file states for the association.",
            null_meaning="The file states no curator for this row.",
        ),
        meaning=Omitted,
    )
    drug: Field[str] = field(
        name="Drug",
        definition=FieldDefinition(
            value=(
                "The drug the file states for the association, as the file's "
                "own JSON-ish text."
            ),
            null_meaning="The file states no drug for this row.",
        ),
        meaning=Omitted,
    )
    drug_full_name: Field[str] = field(
        name="DrugFullName",
        definition=FieldDefinition(
            value=(
                "The drug's full name the file states for the association, "
                "as the file's own JSON-ish text."
            ),
            null_meaning=(
                "The file states no drug full name for this row."
            ),
        ),
        meaning=Omitted,
    )
    drug_status: Field[str] = field(
        name="DrugStatus",
        definition=FieldDefinition(
            value="The drug status the file states for the association.",
            null_meaning="The file states no drug status for this row.",
        ),
        meaning=Omitted,
    )
    evidence_level: Field[str] = field(
        name="EvidenceLevel",
        definition=FieldDefinition(
            value=(
                "The evidence level the file states for the association, in "
                "the file's own vocabulary."
            ),
            null_meaning=(
                "The file states no evidence level for this row."
            ),
        ),
        meaning=Omitted,
    )
    gene: Field[str] = field(
        name="Gene",
        definition=FieldDefinition(
            value=(
                "The gene symbol the file states for the association; the "
                "file's own spelling, with any legacy symbol it uses."
            ),
            null_meaning="The file states no gene symbol for this row.",
        ),
        meaning=Omitted,
    )
    metastatic_tumor_type: Field[str] = field(
        name="MetastaticTumorType",
        definition=FieldDefinition(
            value=(
                "The metastatic tumour type the file states for the "
                "association."
            ),
            null_meaning=(
                "The file states no metastatic tumour type for this row."
            ),
        ),
        meaning=Omitted,
    )
    primary_tumor_acronym: Field[str] = field(
        name="PrimaryTumorAcronym",
        definition=FieldDefinition(
            value="The primary tumour type acronym the file states.",
            null_meaning=(
                "The file states no primary tumour acronym for this row."
            ),
        ),
        meaning=Omitted,
    )
    primary_tumor_type_full_name: Field[str] = field(
        name="PrimaryTumorTypeFullName",
        definition=FieldDefinition(
            value=(
                "The primary tumour type the file states for the "
                "association."
            ),
            null_meaning=(
                "The file states no primary tumour type for this row."
            ),
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        name="Source",
        definition=FieldDefinition(
            value=(
                "The source the file cites for the association, as the "
                "file's own text."
            ),
            null_meaning="The file cites no source for this row.",
        ),
        meaning=Omitted,
    )
    targeting: Field[str] = field(
        name="Targeting",
        definition=FieldDefinition(
            value="The targeting the file states for the association.",
            null_meaning="The file states no targeting for this row.",
        ),
        meaning=Omitted,
    )
    transcript: Field[str] = field(
        name="Transcript",
        definition=FieldDefinition(
            value="The transcript the file states for the association.",
            null_meaning="The file states no transcript for this row.",
        ),
        meaning=Omitted,
    )