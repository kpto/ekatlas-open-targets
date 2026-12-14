"""The pinned cancer gene census archive's statements, keyed by a declared composition."""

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

from project.relation.source.cancer_gene_census_rows import (
    CancerGeneCensusRows,
)

rows = CancerGeneCensusRows.row_source()

concat: Operation[
    [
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


class CancerGeneCensusEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="cancer_gene_census_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per census statement the pinned cancer gene "
                    "census archive states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned cancer gene census archive's statements: "
                    "every gene-disease statement the archive gives, with the "
                    "resource score, the study identifier and the cited "
                    "publications the archive states for it.",
                    limitations=(
                        Limitation(
                            "The archive states no row identifier: the "
                            "evidence key is the composition this relation "
                            "declares — the Ensembl gene, the mapped MONDO "
                            "identifier, the datasource label and the study "
                            "identifier joined by vertical bars — declared "
                            "here, not an accession the source states."
                        ),
                        Limitation(
                            "Measured on the pinned archive, the composition "
                            "names 75,409 of its 82,074 rows: 6,665 rows "
                            "share a composition with another row — they "
                            "differ in the per-consequence sample counts and "
                            "other content this relation does not carry — and "
                            "the archive states no tie-breaker."
                        ),
                        Limitation(
                            "The mapped MONDO identifier is absent from 7,727 "
                            "rows and the study identifier is absent from "
                            "many rows; a missing part contributes nothing to "
                            "the composition."
                        ),
                        Limitation(
                            "The resource score passes through with no "
                            "documented provenance or scale: the archive "
                            "states scores between 0.25 and 1.0 without "
                            "saying what they measure; no rescaling is "
                            "performed here."
                        ),
                        Limitation(
                            "The archive states no direction of effect, on "
                            "the trait or on the target: nothing here supplies "
                            "one."
                        ),
                        Limitation(
                            "The gene and disease identities are the archive's "
                            "own Ensembl and MONDO strings, resolved upstream; "
                            "no mapping is performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene-disease census statement the "
                        "pinned archive states."
                    ),
                    Claim(
                        "Every stated row carries the same datasource label "
                        "'cancer_gene_census' and datatype 'somatic_mutation'."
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
            rows.shape.datasource_id,
            value_expression("|"),
            rows.shape.study_id,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the Ensembl gene, the mapped MONDO "
            "identifier, the datasource label and the study identifier "
            "joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    datatype_id = computed_field(
        rows.shape.datatype_id,
        definition=FieldDefinition(
            "The datatype the archive states for the statement.",
        ),
        meaning=Omitted,
    )
    study_id = computed_field(
        rows.shape.study_id,
        definition=FieldDefinition(
            "The study identifier the archive states for the statement, when "
            "it states one.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource label the archive states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id = computed_field(
        rows.shape.disease_from_source_mapped_id,
        definition=FieldDefinition(
            "The mapped MONDO disease identifier the archive states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The Ensembl gene identifier the archive states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    resource_score = computed_field(
        rows.shape.resource_score,
        definition=FieldDefinition(
            "The resource score the archive states for the statement, on the "
            "archive's own scale; the archive documents no provenance for it.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        rows.shape.literature,
        definition=FieldDefinition(
            "The publication identifiers the archive cites for the statement, "
            "as its own list.",
        ),
        meaning=Omitted,
    )