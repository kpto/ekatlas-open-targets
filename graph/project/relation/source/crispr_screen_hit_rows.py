"""The gene-level entries the 45 pinned CRISPRbrain hit-list files state.

The files state no row identifier of their own, so this relation states no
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

from project.asset.crispr_brain_studies import CrisprBrainStudies


class CrisprScreenHitRows(SourceRelation[CrisprBrainStudies]):
    options = SourceRelationOptions(
        name="crispr_screen_hit_rows",
        contract=Omitted,
    )

    gene: Field[str] = field(
        name="Gene",
        definition=FieldDefinition(
            value=(
                "The gene symbol the file states for the row — measured, the "
                "column also states control entries: 41,920 rows state "
                "'NTC' and further rows state 'negative_control'."
            ),
            null_meaning="The file states no gene for this row.",
        ),
        meaning=Omitted,
    )
    tss: Field[str] = field(
        name="TSS",
        definition=FieldDefinition(
            value=(
                "The transcription-start-site identifier the file states for "
                "the row — measured, the column states bare gene symbols, "
                "symbol_P1 isoform spellings, symbol_ENST... transcript "
                "lists and control-well names such as 'NTC_2106'."
            ),
            null_meaning=(
                "The file states no TSS identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    phenotype_score: Field[float] = field(
        name="Phenotype",
        definition=FieldDefinition(
            value=(
                "The value the file states under the column name Phenotype — "
                "measured, a signed decimal on every row; the file states no "
                "unit or scale for it."
            ),
            null_meaning=(
                "The file states no phenotype score for this row."
            ),
        ),
        meaning=Omitted,
    )
    p_value: Field[float] = field(
        name="P Value",
        definition=FieldDefinition(
            value="The p-value the file states for the row.",
            null_meaning="The file states no p-value for this row.",
        ),
        meaning=Omitted,
    )
    gene_score: Field[float] = field(
        name="Gene Score",
        definition=FieldDefinition(
            value=(
                "The gene score the file states for the row — measured, a "
                "signed decimal; the file states no scale or derivation for "
                "it."
            ),
            null_meaning="The file states no gene score for this row.",
        ),
        meaning=Omitted,
    )
    hit_class: Field[str] = field(
        name="Hit Class",
        definition=FieldDefinition(
            value=(
                "The hit class the file states for the row — measured, "
                "exactly three values: Non-Hit (449,276 rows), Negative Hit "
                "(19,183 rows) and Positive Hit (11,054 rows)."
            ),
            null_meaning=(
                "The file states no hit class for this row. The measured "
                "files state one on every row."
            ),
        ),
        meaning=Omitted,
    )
    p_value_neg_log10: Field[float] = field(
        name="P Value (-Log10)",
        definition=FieldDefinition(
            value=(
                "The negative base-10 logarithm of the p-value the file "
                "states for the row."
            ),
            null_meaning=(
                "The file states no negative-log10 p-value for this row."
            ),
        ),
        meaning=Omitted,
    )
    p_value_signed_neg_log10: Field[float] = field(
        name="P Value (Signed -Log10)",
        definition=FieldDefinition(
            value=(
                "The signed negative base-10 logarithm of the p-value the "
                "file states for the row."
            ),
            null_meaning=(
                "The file states no signed negative-log10 p-value for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    gene_rank: Field[int] = field(
        name="Gene Rank",
        definition=FieldDefinition(
            value=(
                "The rank the file states for the row — measured, spelled as "
                "a decimal and always whole-valued; the file states no "
                "ranking direction."
            ),
            null_meaning="The file states no rank for this row.",
        ),
        meaning=Omitted,
    )
    gene_score_size: Field[float] = field(
        name="Gene Score (Size)",
        definition=FieldDefinition(
            value=(
                "The gene score the file states under the '(Size)' column "
                "name — the file's size-named variant; it states no "
                "derivation for either score."
            ),
            null_meaning="The file states no size gene score for this row.",
        ),
        meaning=Omitted,
    )
    phenotype_size: Field[float] = field(
        name="Phenotype (Size)",
        definition=FieldDefinition(
            value=(
                "The phenotype score the file states under the '(Size)' "
                "column name — the file's size-named variant; it states no "
                "derivation for either."
            ),
            null_meaning=(
                "The file states no size phenotype score for this row."
            ),
        ),
        meaning=Omitted,
    )
    p_value_neg_log10_size: Field[float] = field(
        name="P Value (-Log10) (Size)",
        definition=FieldDefinition(
            value=(
                "The negative-log10 p-value the file states under the "
                "'(Size)' column name — the file's size-named variant; it "
                "states no derivation for it."
            ),
            null_meaning=(
                "The file states no size negative-log10 p-value for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    study: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The study name the row's pinned file carries as its own "
                "name stem: the decoder states the stem, which the metadata "
                "document's screen keys confirm is the screen name. The "
                "files state no study name inside their rows."
            ),
            null_meaning=(
                "The decoder states no study name for this row; it fails "
                "rather than publish one."
            ),
        ),
        meaning=Omitted,
    )