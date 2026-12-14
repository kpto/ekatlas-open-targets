"""The pinned Atlas export's statements, keyed by a declared composition."""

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

from project.relation.source.expression_atlas_evidence_rows import (
    ExpressionAtlasEvidenceRows,
)

rows = ExpressionAtlasEvidenceRows.row_source()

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


class ExpressionAtlasEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="expression_atlas_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per differential-expression statement the "
                    "pinned Atlas export states for a gene, a disease and "
                    "a study contrast"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned Expression Atlas export's "
                    "differential-expression evidence: every statement the "
                    "export gives for a gene, a disease and a study "
                    "contrast — the statistic the export names "
                    "resourceScore, the log2 fold change and its "
                    "percentile rank, the confidence category and the "
                    "cited publications the export gives each statement.",
                    limitations=(
                        Limitation(
                            "The export states no row identifier: the "
                            "evidence key is the composition this relation "
                            "declares — the Ensembl gene, mapped disease "
                            "identifier, study identifier and contrast "
                            "joined by vertical bars — declared here, not "
                            "an accession the source states."
                        ),
                        Limitation(
                            "Measured on the pinned file, the composition "
                            "names 242,544 of the 242,545 rows: exactly "
                            "two rows share the composition (the same "
                            "gene, disease, study and contrast) and "
                            "differ only in the statistics the export "
                            "states — a log2 fold change of -2.7 versus "
                            "-2.3 and a resourceScore of 0.000207 versus "
                            "0.000745 — and the export states no "
                            "tie-breaker."
                        ),
                        Limitation(
                            "The export states no score: the release's "
                            "score is a rescaling of the stated statistics "
                            "with constants the export does not state, and "
                            "this relation declares none. The export "
                            "states a statistic on every row — no null and "
                            "no NaN — so a release policy that promotes an "
                            "absent statistic to the strongest evidence "
                            "has no row to act on here."
                        ),
                        Limitation(
                            "The resourceScore column is bounded at 0.05: "
                            "no stated value exceeds it and 36 rows sit at "
                            "exactly 0.05 — a ceiling the export does not "
                            "state. The percentile rank is stated only "
                            "between 62 and 100 on every row — a floor the "
                            "export does not state."
                        ),
                        Limitation(
                            "The file states no direction of effect: "
                            "nothing here supplies one, and the sign of "
                            "the fold change is the export's own statistic, "
                            "not a direction the export names."
                        ),
                        Limitation(
                            "The cited publications are absent from 44,697 "
                            "rows and the biosample terms from 3,773; both "
                            "are collected sets over the statement, not "
                            "part of its identity."
                        ),
                        Limitation(
                            "The mapped disease identifier column mixes "
                            "five namespaces in one column (EFO, MONDO, "
                            "Orphanet, HP, DOID); resolving them to a "
                            "single disease identity is a mapping this "
                            "relation does not perform."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one differential-expression statement "
                        "the pinned export states for a gene, a disease "
                        "and a study contrast."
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
            rows.shape.study_id,
            value_expression("|"),
            rows.shape.contrast,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the Ensembl gene, mapped disease "
            "identifier, study identifier and contrast joined by vertical "
            "bars.",
        ),
        meaning=Omitted,
    )
    biosamples_from_source = computed_field(
        rows.shape.biosamples_from_source,
        definition=FieldDefinition(
            "The biosample terms the export states for the row, as its own "
            "list.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        rows.shape.confidence,
        definition=FieldDefinition(
            "The confidence category the export states for the statement.",
        ),
        meaning=Omitted,
    )
    contrast = computed_field(
        rows.shape.contrast,
        definition=FieldDefinition(
            "The contrast text the export states for the statement.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource label the export states for the statement.",
        ),
        meaning=Omitted,
    )
    datatype_id = computed_field(
        rows.shape.datatype_id,
        definition=FieldDefinition(
            "The datatype the export states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id = computed_field(
        rows.shape.disease_from_source_mapped_id,
        definition=FieldDefinition(
            "The mapped disease identifier the export states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        rows.shape.literature,
        definition=FieldDefinition(
            "The publication identifiers the export cites for the "
            "statement, as its own list.",
        ),
        meaning=Omitted,
    )
    log2_fold_change_percentile_rank = computed_field(
        rows.shape.log2_fold_change_percentile_rank,
        definition=FieldDefinition(
            "The percentile rank the export states for the statement's "
            "log2 fold change.",
        ),
        meaning=Omitted,
    )
    log2_fold_change_value = computed_field(
        rows.shape.log2_fold_change_value,
        definition=FieldDefinition(
            "The log2 fold change the export states for the statement.",
        ),
        meaning=Omitted,
    )
    resource_score = computed_field(
        rows.shape.resource_score,
        definition=FieldDefinition(
            "The statistic the export states for the statement under the "
            "column name resourceScore.",
        ),
        meaning=Omitted,
    )
    study_id = computed_field(
        rows.shape.study_id,
        definition=FieldDefinition(
            "The study identifier the export states for the statement.",
        ),
        meaning=Omitted,
    )
    study_overview = computed_field(
        rows.shape.study_overview,
        definition=FieldDefinition(
            "The study overview text the export states for the statement.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The Ensembl gene identifier the export states for the target.",
        ),
        meaning=Omitted,
    )
