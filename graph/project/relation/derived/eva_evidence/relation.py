"""The pinned EVA export's evidence rows, keyed by a declared composition."""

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

from project.relation.source.eva_evidence_rows import EvaEvidenceRows

rows = EvaEvidenceRows.row_source()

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


class EvaEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="eva_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per evidence row the pinned EVA file states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned EVA export's variant-disease evidence: "
                    "every row the file states for a ClinVar record, variant "
                    "and gene — the clinical significances, the review "
                    "confidence, the disease statement, the consequence and "
                    "the allele origins the file gives each row.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the datasource label, ClinVar record accession, "
                            "ClinVar variant accession, Ensembl gene and "
                            "mapped MONDO identifier joined by vertical bars "
                            "— declared here, not an accession the source "
                            "states."
                        ),
                        Limitation(
                            "Measured on the pinned file, the composition "
                            "names 4,227,767 of its 4,228,796 rows: 1,029 "
                            "rows share a composition with another row — the "
                            "same datasource, record, variant and gene under "
                            "the same mapped MONDO state different disease "
                            "labels — and the file states no tie-breaker."
                        ),
                        Limitation(
                            "The mapped MONDO identifier is absent from "
                            "78,221 rows; a missing part contributes nothing "
                            "to the composition, so those rows' keys name "
                            "less than the full composition."
                        ),
                        Limitation(
                            "The file states no score: mapping the clinical "
                            "significances and the review confidence onto a "
                            "bounded ranking score is a policy the file does "
                            "not state, and this relation declares none."
                        ),
                        Limitation(
                            "The file states no direction of effect, on the "
                            "trait or on the target: nothing here supplies "
                            "one, and the significances' own vocabulary "
                            "includes benign, uncertain and conflicting "
                            "classifications."
                        ),
                        Limitation(
                            "The gene and disease identities are the file's "
                            "own Ensembl and MONDO strings, resolved by an "
                            "upstream export outside the pinned inputs; no "
                            "mapping is performed here."
                        ),
                        Limitation(
                            "The file mixes two datasources in one export: "
                            "the 'eva' label the platform's germline dataset "
                            "reads and the 'eva_somatic' label its somatic "
                            "dataset reads; this relation states both and "
                            "splits neither."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one evidence statement the pinned file "
                        "states for a datasource's ClinVar record, variant, "
                        "gene and mapped disease."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.datasource_id.apply(
            concat,
            value_expression("|"),
            rows.shape.study_id,
            value_expression("|"),
            rows.shape.variant_from_source_id,
            value_expression("|"),
            rows.shape.target_from_source_id,
            value_expression("|"),
            rows.shape.disease_from_source_mapped_id,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the datasource label, ClinVar record "
            "accession, ClinVar variant accession, Ensembl gene and mapped "
            "MONDO identifier joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource label the export states for the row.",
        ),
        meaning=Omitted,
    )
    datatype_id = computed_field(
        rows.shape.datatype_id,
        definition=FieldDefinition(
            "The datatype the export states for the row.",
        ),
        meaning=Omitted,
    )
    study_id = computed_field(
        rows.shape.study_id,
        definition=FieldDefinition(
            "The ClinVar record accession the export states for the row.",
        ),
        meaning=Omitted,
    )
    variant_from_source_id = computed_field(
        rows.shape.variant_from_source_id,
        definition=FieldDefinition(
            "The ClinVar variant accession the export states for the row.",
        ),
        meaning=Omitted,
    )
    variant_id = computed_field(
        rows.shape.variant_id,
        definition=FieldDefinition(
            "The coordinate-composition variant identifier the export states "
            "for the row.",
        ),
        meaning=Omitted,
    )
    variant_rs_id = computed_field(
        rows.shape.variant_rs_id,
        definition=FieldDefinition(
            "The dbSNP rs identifier the export states for the row.",
        ),
        meaning=Omitted,
    )
    variant_hgvs_id = computed_field(
        rows.shape.variant_hgvs_id,
        definition=FieldDefinition(
            "The HGVS expression the export states for the row.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The Ensembl gene identifier the export states for the row.",
        ),
        meaning=Omitted,
    )
    disease_from_source = computed_field(
        rows.shape.disease_from_source,
        definition=FieldDefinition(
            "The disease label the export states for the row.",
        ),
        meaning=Omitted,
    )
    disease_from_source_id = computed_field(
        rows.shape.disease_from_source_id,
        definition=FieldDefinition(
            "The source disease identifier the export states for the row.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id = computed_field(
        rows.shape.disease_from_source_mapped_id,
        definition=FieldDefinition(
            "The mapped MONDO disease identifier the export states for the "
            "row.",
        ),
        meaning=Omitted,
    )
    variant_functional_consequence_id = computed_field(
        rows.shape.variant_functional_consequence_id,
        definition=FieldDefinition(
            "The sequence-ontology consequence identifier the export states "
            "for the row.",
        ),
        meaning=Omitted,
    )
    clinical_significances = computed_field(
        rows.shape.clinical_significances,
        definition=FieldDefinition(
            "The clinical significances the export states for the row, as "
            "its own list.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        rows.shape.confidence,
        definition=FieldDefinition(
            "The review-confidence statement the export gives the row.",
        ),
        meaning=Omitted,
    )
    allele_origins = computed_field(
        rows.shape.allele_origins,
        definition=FieldDefinition(
            "The allele origins the export states for the row, as its own "
            "list.",
        ),
        meaning=Omitted,
    )
    cohort_phenotypes = computed_field(
        rows.shape.cohort_phenotypes,
        definition=FieldDefinition(
            "The cohort phenotype labels the export states for the row, as "
            "its own list.",
        ),
        meaning=Omitted,
    )
    allelic_requirements = computed_field(
        rows.shape.allelic_requirements,
        definition=FieldDefinition(
            "The allelic requirements the export states for the row, as its "
            "own list.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        rows.shape.literature,
        definition=FieldDefinition(
            "The publication identifiers the export cites for the row, as "
            "its own list.",
        ),
        meaning=Omitted,
    )
    release_date = computed_field(
        rows.shape.release_date,
        definition=FieldDefinition(
            "The date the export states for the row; the file states no "
            "event the date refers to.",
        ),
        meaning=Omitted,
    )