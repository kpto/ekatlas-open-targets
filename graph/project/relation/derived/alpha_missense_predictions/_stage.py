"""The AlphaMissense predictions at the file's own rows, per file.

Each stage pins one pinned file's rows: the coordinate composition the
index names, composed from the chromosome, position and alleles the file
states, with the file's precedence rank as a declared constant. The
isoform file's verbatim repetitions are deduplicated here; the canonical
file states each of its (variant, transcript) predictions once.
"""

from ekatlas import (
    Definition,
    FieldDefinition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.alphamissense_canonical_predictions import (
    AlphaMissenseCanonicalPredictions,
)
from project.relation.source.alphamissense_isoform_predictions import (
    AlphaMissenseIsoformPredictions,
)

canonical_rows = AlphaMissenseCanonicalPredictions.row_source()
isoform_rows = AlphaMissenseIsoformPredictions.row_source().distinct()


class CanonicalAlphaMissenseRows(Stage(canonical_rows)):
    options = StageOptions(
        name="canonical_alpha_missense_rows",
        definition=Definition(
            grain=(
                "one row per (variant coordinate composition, transcript) "
                "prediction the canonical AlphaMissense file states"
            ),
            identity=("variant_id", "transcript_id"),
        ),
    )

    variant_id = computed_field(
        canonical_rows.shape.chromosome.alter_rows().drop_null()
        .replace("chrM", "MT")
        .replace("chr", "")
        .append("_")
        .append(canonical_rows.shape.position.alter_rows().drop_null()
                .to_string())
        .append("_")
        .append(canonical_rows.shape.reference_allele.alter_rows()
                .drop_null())
        .append("_")
        .append(canonical_rows.shape.alternate_allele.alter_rows()
                .drop_null()),
        definition=FieldDefinition(
            "The coordinate composition the file states as chromosome, "
            "position, reference and alternate allele joined by "
            "underscores, translated to the chromosome naming the variant "
            "index uses.",
        ),
        meaning=Omitted,
    )
    transcript_id = computed_field(
        canonical_rows.shape.transcript_id,
        definition=FieldDefinition(
            "The Ensembl transcript identifier the file states for the "
            "prediction, with its version suffix.",
        ),
        meaning=Omitted,
    )
    am_pathogenicity = computed_field(
        canonical_rows.shape.am_pathogenicity,
        definition=FieldDefinition(
            "The AlphaMissense pathogenicity score the file states for the "
            "variant on this transcript.",
        ),
        meaning=Omitted,
    )
    am_class = computed_field(
        canonical_rows.shape.am_class,
        definition=FieldDefinition(
            "The AlphaMissense classification the file states for the "
            "variant on this transcript.",
        ),
        meaning=Omitted,
    )
    source_rank = computed_field(
        value_expression(0),
        definition=FieldDefinition(
            "The file's precedence rank: 0 for the canonical file, whose "
            "prediction stands where both files state one (variant, "
            "transcript).",
        ),
        meaning=Omitted,
    )


class IsoformAlphaMissenseRows(Stage(isoform_rows)):
    options = StageOptions(
        name="isoform_alpha_missense_rows",
        definition=Definition(
            grain=(
                "one row per (variant coordinate composition, transcript) "
                "prediction the isoform AlphaMissense file states, its "
                "verbatim repetitions stated once"
            ),
            identity=("variant_id", "transcript_id"),
        ),
    )

    variant_id = computed_field(
        isoform_rows.shape.chromosome.alter_rows().drop_null()
        .replace("chrM", "MT")
        .replace("chr", "")
        .append("_")
        .append(isoform_rows.shape.position.alter_rows().drop_null()
                .to_string())
        .append("_")
        .append(isoform_rows.shape.reference_allele.alter_rows()
                .drop_null())
        .append("_")
        .append(isoform_rows.shape.alternate_allele.alter_rows()
                .drop_null()),
        definition=FieldDefinition(
            "The coordinate composition the file states as chromosome, "
            "position, reference and alternate allele joined by "
            "underscores, translated to the chromosome naming the variant "
            "index uses.",
        ),
        meaning=Omitted,
    )
    transcript_id = computed_field(
        isoform_rows.shape.transcript_id,
        definition=FieldDefinition(
            "The Ensembl transcript identifier the file states for the "
            "prediction, with its version suffix.",
        ),
        meaning=Omitted,
    )
    am_pathogenicity = computed_field(
        isoform_rows.shape.am_pathogenicity,
        definition=FieldDefinition(
            "The AlphaMissense pathogenicity score the file states for the "
            "variant on this transcript.",
        ),
        meaning=Omitted,
    )
    am_class = computed_field(
        isoform_rows.shape.am_class,
        definition=FieldDefinition(
            "The AlphaMissense classification the file states for the "
            "variant on this transcript.",
        ),
        meaning=Omitted,
    )
    source_rank = computed_field(
        value_expression(1),
        definition=FieldDefinition(
            "The file's precedence rank: 1 for the isoform file, whose "
            "prediction stands where the canonical file states none for "
            "the (variant, transcript).",
        ),
        meaning=Omitted,
    )
