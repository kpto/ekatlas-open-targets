"""The evidence rows the pinned EVA evidence file states.

The file states no row identity of its own, so this relation states no
contract; the evidence relation that declares the composition it keys on
carries the contract.
"""

from ekatlas import (
    Array,
    Date,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.eva_evidence import EvaEvidence


class EvaEvidenceRows(SourceRelation[EvaEvidence]):
    options = SourceRelationOptions(
        name="eva_evidence_rows",
        contract=Omitted,
    )

    datasource_id: Field[str] = field(
        name="datasourceId",
        definition=FieldDefinition(
            value=(
                "The datasource label the export states for the row: 'eva' "
                "or 'eva_somatic'."
            ),
            null_meaning="The export states no datasource label for this row.",
        ),
        meaning=Omitted,
    )
    datatype_id: Field[str] = field(
        name="datatypeId",
        definition=FieldDefinition(
            value=(
                "The datatype the export states for the row, one per "
                "datasource label."
            ),
            null_meaning="The export states no datatype for this row.",
        ),
        meaning=Omitted,
    )
    study_id: Field[str] = field(
        name="studyId",
        definition=FieldDefinition(
            value=(
                "The ClinVar record accession (RCV) the export states for "
                "the variant-condition record."
            ),
            null_meaning="The export states no record accession for this row.",
        ),
        meaning=Omitted,
    )
    variant_from_source_id: Field[str] = field(
        name="variantFromSourceId",
        definition=FieldDefinition(
            value=(
                "The ClinVar variant accession (VCV) the export states for "
                "the variant."
            ),
            null_meaning=(
                "The export states no ClinVar variant accession for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    variant_id: Field[str] = field(
        name="variantId",
        definition=FieldDefinition(
            value=(
                "The variant identifier the export states as the coordinate "
                "composition: chromosome, position, reference and alternate "
                "allele joined by underscores."
            ),
            null_meaning=(
                "The export states no coordinate composition for this row."
            ),
        ),
        meaning=Omitted,
    )
    variant_rs_id: Field[str] = field(
        name="variantRsId",
        definition=FieldDefinition(
            value="The variant's dbSNP rs identifier when stated.",
            null_meaning="The export states no rs identifier for this row.",
        ),
        meaning=Omitted,
    )
    variant_hgvs_id: Field[str] = field(
        name="variantHgvsId",
        definition=FieldDefinition(
            value="The variant's HGVS expression when stated.",
            null_meaning="The export states no HGVS expression for this row.",
        ),
        meaning=Omitted,
    )
    target_from_source_id: Field[str] = field(
        name="targetFromSourceId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the export states for the "
                "target."
            ),
            null_meaning=(
                "The export states no target identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source: Field[str] = field(
        name="diseaseFromSource",
        definition=FieldDefinition(
            value="The disease label the export states for the row.",
            null_meaning="The export states no disease label for this row.",
        ),
        meaning=Omitted,
    )
    disease_from_source_id: Field[str] = field(
        name="diseaseFromSourceId",
        definition=FieldDefinition(
            value=(
                "The disease identifier the export states as its own source "
                "identifier."
            ),
            null_meaning=(
                "The export states no source disease identifier for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id: Field[str] = field(
        name="diseaseFromSourceMappedId",
        definition=FieldDefinition(
            value=(
                "The mapped MONDO disease identifier the export states for "
                "the row."
            ),
            null_meaning=(
                "The export states no mapped MONDO identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    variant_functional_consequence_id: Field[str] = field(
        name="variantFunctionalConsequenceId",
        definition=FieldDefinition(
            value=(
                "The sequence-ontology consequence identifier the export "
                "states for the variant."
            ),
            null_meaning=(
                "The export states no consequence identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    clinical_significances: Field[Array[str]] = field(
        name="clinicalSignificances",
        definition=FieldDefinition(
            value=(
                "The clinical significances the export states for the row, "
                "as its own list."
            ),
            null_meaning=(
                "The export states no clinical significance for this row."
            ),
        ),
        meaning=Omitted,
    )
    confidence: Field[str] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The review-confidence statement the export gives for the "
                "row's assertion."
            ),
            null_meaning=(
                "The export states no review confidence for this row."
            ),
        ),
        meaning=Omitted,
    )
    allele_origins: Field[Array[str]] = field(
        name="alleleOrigins",
        definition=FieldDefinition(
            value=(
                "The allele origins the export states for the variant, as "
                "its own list."
            ),
            null_meaning="The export states no allele origin for this row.",
        ),
        meaning=Omitted,
    )
    cohort_phenotypes: Field[Array[str]] = field(
        name="cohortPhenotypes",
        definition=FieldDefinition(
            value=(
                "The cohort phenotype labels the export states for the "
                "row, as its own list."
            ),
            null_meaning=(
                "The export states no cohort phenotype for this row."
            ),
        ),
        meaning=Omitted,
    )
    allelic_requirements: Field[Array[str]] = field(
        name="allelicRequirements",
        definition=FieldDefinition(
            value=(
                "The allelic requirements the export states for the row, as "
                "its own list."
            ),
            null_meaning=(
                "The export states no allelic requirement for this row."
            ),
        ),
        meaning=Omitted,
    )
    literature: Field[Array[str]] = field(
        name="literature",
        definition=FieldDefinition(
            value=(
                "The publication identifiers the export cites for the row, "
                "as its own list."
            ),
            null_meaning=(
                "The export cites no publication for this row."
            ),
        ),
        meaning=Omitted,
    )
    release_date: Field[Date] = field(
        name="releaseDate",
        definition=FieldDefinition(
            value=(
                "The date the export states for the row; the file states no "
                "event the date refers to."
            ),
            null_meaning="The export states no date for this row.",
        ),
        meaning=Omitted,
    )