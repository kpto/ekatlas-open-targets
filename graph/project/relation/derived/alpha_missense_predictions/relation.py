"""The AlphaMissense predictions for the variants the index names."""

from typing import cast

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
    RowSource,
    computed_field,
)

from project.relation.derived.alpha_missense_predictions._stage import (
    CanonicalAlphaMissenseRows,
    IsoformAlphaMissenseRows,
)
from project.relation.derived.variant_index.relation import VariantIndex

prediction_rows = CanonicalAlphaMissenseRows.row_source().union(
    cast(
        RowSource[CanonicalAlphaMissenseRows],
        IsoformAlphaMissenseRows.row_source(),
    ),
)

index_scoped_rows = prediction_rows.join(
    VariantIndex.row_source(),
    on=lambda predictions, index: (
        predictions.variant_id,
        index.variant_id.alter_rows().drop_null(),
    ),
    how="inner",
)


class AlphaMissensePredictions(DerivedRelation(index_scoped_rows)):
    options = DerivedRelationOptions(
        name="alpha_missense_predictions",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per (variant coordinate composition, "
                    "transcript) prediction the two AlphaMissense files "
                    "state for a variant the index names"
                ),
                identity=("variant_id", "transcript_id", "source_rank"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the AlphaMissense pathogenicity predictions "
                    "the pinned files make about the platform's variant "
                    "universe: for every (variant coordinate composition, "
                    "transcript) prediction the two files state, "
                    "restricted to the variants the index names, the "
                    "score, the classification and the file the "
                    "prediction came from.",
                    limitations=(
                        Limitation(
                            "The chr-prefixed chromosome naming the files "
                            "state is translated to the index's: chrM "
                            "becomes MT and the chr prefix is dropped. A "
                            "chromosome the files state outside the "
                            "index's universe matches no index row and is "
                            "absent here."
                        ),
                        Limitation(
                            "The predictions are model pathogenicity "
                            "scores over the transcripts the files "
                            "predict; they state nothing about "
                            "consequence class, loss-of-function, "
                            "splicing, regulatory effects or clinical "
                            "significance."
                        ),
                        Limitation(
                            "The isoform file repeats some rows verbatim; "
                            "its rows are deduplicated here, the "
                            "canonical file states each of its (variant, "
                            "transcript) predictions once."
                        ),
                        Limitation(
                            "Where both files state one (variant, "
                            "transcript), both rows are present and the "
                            "precedence rank tells them apart; resolving "
                            "the overlap is the selection's decision, not "
                            "this relation's."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one (variant coordinate composition, "
                        "transcript) prediction one pinned file states "
                        "for a variant the index names; the coordinate "
                        "composition is the identity the index states."
                    ),
                    Claim(
                        "The canonical file's rows carry the precedence "
                        "rank 0 and the isoform file's the rank 1."
                    ),
                ),
            ),
        ),
    )

    variant_id = computed_field(
        index_scoped_rows.shape.left.extract(
            lambda predictions: predictions.variant_id,
        ),
        definition=FieldDefinition(
            "The coordinate composition the files state as chromosome, "
            "position, reference and alternate allele joined by "
            "underscores, in the naming the variant index uses.",
        ),
        meaning=Omitted,
    )
    transcript_id = computed_field(
        index_scoped_rows.shape.left.extract(
            lambda predictions: predictions.transcript_id,
        ),
        definition=FieldDefinition(
            "The Ensembl transcript identifier the file states for the "
            "prediction, with its version suffix.",
        ),
        meaning=Omitted,
    )
    am_pathogenicity = computed_field(
        index_scoped_rows.shape.left.extract(
            lambda predictions: predictions.am_pathogenicity,
        ),
        definition=FieldDefinition(
            "The AlphaMissense pathogenicity score the file states for "
            "the variant on this transcript, in [0, 1]: higher means more "
            "likely pathogenic.",
        ),
        meaning=Omitted,
    )
    am_class = computed_field(
        index_scoped_rows.shape.left.extract(
            lambda predictions: predictions.am_class,
        ),
        definition=FieldDefinition(
            "The AlphaMissense classification the file states for the "
            "variant on this transcript: likely_pathogenic, ambiguous or "
            "likely_benign.",
        ),
        meaning=Omitted,
    )
    source_rank = computed_field(
        index_scoped_rows.shape.left.extract(
            lambda predictions: predictions.source_rank,
        ),
        definition=FieldDefinition(
            "The file the prediction came from: 0 for the canonical file, "
            "1 for the isoform file.",
        ),
        meaning=Omitted,
    )
