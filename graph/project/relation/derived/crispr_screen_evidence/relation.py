"""The pinned CRISPRbrain hit-list files' entries, keyed by a declared composition."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.source.crispr_screen_hit_rows import CrisprScreenHitRows

rows = CrisprScreenHitRows.row_source()


class CrisprScreenEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="crispr_screen_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene-level entry the 45 pinned CRISPRbrain "
                    "hit-list files state — every row of those files, the "
                    "Non-Hit rows and the control entries the files state "
                    "included"
                ),
                identity=("study", "gene", "tss", "phenotype_score"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned CRISPRbrain hit-list files' entries: "
                    "every row the 45 files state for a gene or control "
                    "entry — the p-value, gene score, rank and size variants "
                    "the files give, the hit class the file assigns and the "
                    "score the file states under Phenotype.",
                    limitations=(
                        Limitation(
                            "The files state no row identifier: the identity "
                            "is the composition this relation declares — the "
                            "study name, gene symbol, TSS identifier and "
                            "phenotype score — declared here, not an "
                            "accession the source states. The study name is "
                            "the file's own name stem, which the metadata "
                            "document's screen keys confirm; a renamed file "
                            "would move its rows' study name."
                        ),
                        Limitation(
                            "Measured, the declared composition names "
                            "479,480 of the 479,513 stated rows: 32 groups "
                            "(65 rows) share one composition — 25 groups "
                            "stated verbatim across every column and 7 "
                            "differing only in columns outside the "
                            "composition — and all 65 rows are Non-Hit. The "
                            "files state no tie-breaker; rows sharing a "
                            "composition collapse into one record at the "
                            "binding."
                        ),
                        Limitation(
                            "The release's selections are not restated: the "
                            "published dataset keeps only the Positive and "
                            "Negative Hit rows of the 23 studies its curated "
                            "mapping covers — 18,711 of the 30,237 hit rows "
                            "the files state — expands multi-disease mappings "
                            "and drops rows whose targets it cannot resolve, "
                            "to 21,631 published rows. This relation states "
                            "every row as the files state them."
                        ),
                        Limitation(
                            "The release rescales the stated p-value into "
                            "its score with anchors the files do not state; "
                            "this relation declares no rescaled score. The "
                            "release joins disease identities, cell-type and "
                            "genotype annotation, study overviews and "
                            "literature the files do not state; none is "
                            "restated here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene-level entry the pinned hit-list "
                        "files state for a gene or control entry."
                    ),
                    Claim(
                        "Every stated row carries the gene, TSS identifier, "
                        "phenotype score, p-value, gene score, hit class and "
                        "rank; measured, no declared column is null on any "
                        "row."
                    ),
                ),
            ),
        ),
    )

    study = computed_field(
        rows.shape.study,
        definition=FieldDefinition(
            "The study name the row's pinned file carries as its name stem.",
        ),
        meaning=Omitted,
    )
    gene = computed_field(
        rows.shape.gene,
        definition=FieldDefinition(
            "The gene symbol the file states for the entry — the column also "
            "states the control entries, measured.",
        ),
        meaning=Omitted,
    )
    tss = computed_field(
        rows.shape.tss,
        definition=FieldDefinition(
            "The transcription-start-site identifier the file states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    phenotype_score = computed_field(
        rows.shape.phenotype_score,
        definition=FieldDefinition(
            "The score the file states under the column name Phenotype.",
        ),
        meaning=Omitted,
    )
    p_value = computed_field(
        rows.shape.p_value,
        definition=FieldDefinition(
            "The p-value the file states for the entry.",
        ),
        meaning=Omitted,
    )
    gene_score = computed_field(
        rows.shape.gene_score,
        definition=FieldDefinition(
            "The gene score the file states for the entry.",
        ),
        meaning=Omitted,
    )
    hit_class = computed_field(
        rows.shape.hit_class,
        definition=FieldDefinition(
            "The hit class the file states for the entry.",
        ),
        meaning=Omitted,
    )
    p_value_neg_log10 = computed_field(
        rows.shape.p_value_neg_log10,
        definition=FieldDefinition(
            "The negative-log10 p-value the file states for the entry.",
        ),
        meaning=Omitted,
    )
    p_value_signed_neg_log10 = computed_field(
        rows.shape.p_value_signed_neg_log10,
        definition=FieldDefinition(
            "The signed negative-log10 p-value the file states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    gene_rank = computed_field(
        rows.shape.gene_rank,
        definition=FieldDefinition(
            "The rank the file states for the entry.",
        ),
        meaning=Omitted,
    )
    gene_score_size = computed_field(
        rows.shape.gene_score_size,
        definition=FieldDefinition(
            "The size-named gene score variant the file states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    phenotype_size = computed_field(
        rows.shape.phenotype_size,
        definition=FieldDefinition(
            "The size-named phenotype score variant the file states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    p_value_neg_log10_size = computed_field(
        rows.shape.p_value_neg_log10_size,
        definition=FieldDefinition(
            "The size-named negative-log10 p-value variant the file states "
            "for the entry.",
        ),
        meaning=Omitted,
    )