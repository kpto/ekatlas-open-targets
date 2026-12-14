"""The per-gene measurements the 9 pinned CRISPRbrain perturbation files state.

These files state no Hit Class column and no row identifier of their own,
and no downstream relation reads them; this relation is the slice's faithful
decode of that header shape and states no contract.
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


class CrisprScreenPerturbationRows(SourceRelation[CrisprBrainStudies]):
    options = SourceRelationOptions(
        name="crispr_screen_perturbation_rows",
        contract=Omitted,
    )

    gene: Field[str] = field(
        name="Gene",
        definition=FieldDefinition(
            value=(
                "The gene symbol the file states for the row's gene — "
                "measured, a gene is measured under several of the file's "
                "stated names."
            ),
            null_meaning="The file states no gene for this row.",
        ),
        meaning=Omitted,
    )
    log2_cpm: Field[float] = field(
        name="Log2CPM",
        definition=FieldDefinition(
            value=(
                "The log2 counts-per-million the file states for the row — "
                "the file states no unit beyond the column name."
            ),
            null_meaning="The file states no log2 CPM for this row.",
        ),
        meaning=Omitted,
    )
    log2_fc: Field[float] = field(
        name="Log2FC",
        definition=FieldDefinition(
            value=(
                "The log2 fold change the file states for the row — the file "
                "states no contrast or reference population for it."
            ),
            null_meaning=(
                "The file states no log2 fold change for this row."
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
    fdr: Field[float] = field(
        name="FDR",
        definition=FieldDefinition(
            value=(
                "The false-discovery rate the file states for the row — the "
                "file states no correction method for it."
            ),
            null_meaning="The file states no FDR for this row.",
        ),
        meaning=Omitted,
    )
    stated_name: Field[str] = field(
        name="name",
        definition=FieldDefinition(
            value=(
                "The name the file states for the row — measured, a "
                "gene-symbol spelling; each file states between 27 and 184 "
                "distinct names, each shared by many rows. The release's "
                "transformer skipped files of this shape, so no release "
                "semantics attach to the column."
            ),
            null_meaning="The file states no name for this row.",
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