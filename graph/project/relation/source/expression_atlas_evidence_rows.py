"""The differential-expression evidence rows the pinned Atlas export states.

The export states no row identity, so this relation states no contract; the
evidence relation that declares the composition it keys on carries the
contract.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.expression_atlas_evidence import ExpressionAtlasEvidence


class ExpressionAtlasEvidenceRows(SourceRelation[ExpressionAtlasEvidence]):
    options = SourceRelationOptions(
        name="expression_atlas_evidence_rows",
        contract=Omitted,
    )

    biosamples_from_source: Field[Array[str]] = field(
        name="biosamplesFromSource",
        definition=FieldDefinition(
            value=(
                "The biosample terms the export states for the row, as its "
                "own list; the stated terms mix four namespaces: UBERON "
                "(230,891 terms), CL (6,459), EFO (1,410) and BTO (12)."
            ),
            null_meaning=(
                "The export states no biosample term for this row."
            ),
        ),
        meaning=Omitted,
    )
    confidence: Field[str] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The confidence category the export states for the row: "
                "'low' (43,934 rows), 'medium' (100,394) or 'high' "
                "(98,217)."
            ),
            null_meaning="The export states no confidence category.",
        ),
        meaning=Omitted,
    )
    contrast: Field[str] = field(
        name="contrast",
        definition=FieldDefinition(
            value=(
                "The contrast text the export states for the row, in the "
                "form '<condition> vs <comparison>'."
            ),
            null_meaning="The export states no contrast for this row.",
        ),
        meaning=Omitted,
    )
    datasource_id: Field[str] = field(
        name="datasourceId",
        definition=FieldDefinition(
            value=(
                "The datasource label the export states for the row; every "
                "stated row carries the same label."
            ),
            null_meaning="The export states no datasource label for this row.",
        ),
        meaning=Omitted,
    )
    datatype_id: Field[str] = field(
        name="datatypeId",
        definition=FieldDefinition(
            value=(
                "The datatype the export states for the row; every stated "
                "row carries the same datatype."
            ),
            null_meaning="The export states no datatype for this row.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id: Field[str] = field(
        name="diseaseFromSourceMappedId",
        definition=FieldDefinition(
            value=(
                "The mapped disease identifier the export states for the "
                "row; the pinned file mixes five namespaces in this one "
                "column: EFO (205,907 rows), MONDO (19,093), Orphanet "
                "(8,121), HP (6,667) and DOID (2,757)."
            ),
            null_meaning=(
                "The export states no mapped disease identifier for this "
                "row."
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
            null_meaning="The export cites no publication for this row.",
        ),
        meaning=Omitted,
    )
    log2_fold_change_percentile_rank: Field[int] = field(
        name="log2FoldChangePercentileRank",
        definition=FieldDefinition(
            value=(
                "The percentile rank the export states for the row's log2 "
                "fold change."
            ),
            null_meaning=(
                "The export states no percentile rank for this row."
            ),
        ),
        meaning=Omitted,
    )
    log2_fold_change_value: Field[float] = field(
        name="log2FoldChangeValue",
        definition=FieldDefinition(
            value=(
                "The log2 fold change the export states for the row's "
                "contrast."
            ),
            null_meaning=(
                "The export states no log2 fold change for this row."
            ),
        ),
        meaning=Omitted,
    )
    resource_score: Field[float] = field(
        name="resourceScore",
        definition=FieldDefinition(
            value=(
                "The statistic the export states for the row under the "
                "column name resourceScore; the release reads this column "
                "as the contrast's p-value, and no stated value exceeds "
                "0.05 (36 rows sit at exactly 0.05)."
            ),
            null_meaning=(
                "The export states no statistic for this row."
            ),
        ),
        meaning=Omitted,
    )
    study_id: Field[str] = field(
        name="studyId",
        definition=FieldDefinition(
            value=(
                "The study identifier the export states for the row; "
                "stated rows use the ArrayExpress accession family "
                "(E-GEOD-, E-MTAB-, E-MEXP-, E-TABM-, E-ENAD-, E-CURD-)."
            ),
            null_meaning="The export states no study identifier for this row.",
        ),
        meaning=Omitted,
    )
    study_overview: Field[str] = field(
        name="studyOverview",
        definition=FieldDefinition(
            value=(
                "The study overview text the export states for the row; "
                "every stated row carries one."
            ),
            null_meaning="The export states no study overview for this row.",
        ),
        meaning=Omitted,
    )
    target_from_source_id: Field[str] = field(
        name="targetFromSourceId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the export states for the "
                "target; every stated row uses the ENSG namespace."
            ),
            null_meaning="The export states no target identifier for this row.",
        ),
        meaning=Omitted,
    )
