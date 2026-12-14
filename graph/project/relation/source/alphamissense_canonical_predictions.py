"""The per-variant predictions the pinned canonical AlphaMissense file states.

The read is positional: the relation types the file's full row, and the
decoder assigns the declared names by position. The slice consumes the
coordinate composition, the transcript, the score and the classification;
the genome, UniProt accession and protein change columns feed no derived
relation here. The file states no row identity, so the relation states no
contract; the variant annotation slice carries it.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.alphamissense import AlphaMissense


class AlphaMissenseCanonicalPredictions(SourceRelation[AlphaMissense]):
    options = SourceRelationOptions(
        name="alphamissense_canonical_predictions",
        contract=Omitted,
    )

    chromosome: Field[str] = field(
        name="CHROM",
        definition=FieldDefinition(
            value=(
                "The chromosome the file states for the variant, chr-"
                "prefixed: chr1 to chr22, chrX, chrY or chrM for MT."
            ),
            null_meaning=(
                "The file states no chromosome for this row."
            ),
        ),
        meaning=Omitted,
    )
    position: Field[int] = field(
        name="POS",
        definition=FieldDefinition(
            value=(
                "The genomic position the file states for the variant."
            ),
            null_meaning=(
                "The file states no position for this row."
            ),
        ),
        meaning=Omitted,
    )
    reference_allele: Field[str] = field(
        name="REF",
        definition=FieldDefinition(
            value=(
                "The reference allele the file states for the variant."
            ),
            null_meaning=(
                "The file states no reference allele for this row."
            ),
        ),
        meaning=Omitted,
    )
    alternate_allele: Field[str] = field(
        name="ALT",
        definition=FieldDefinition(
            value=(
                "The alternate allele the file states for the variant."
            ),
            null_meaning=(
                "The file states no alternate allele for this row."
            ),
        ),
        meaning=Omitted,
    )
    genome: Field[str] = field(
        name="genome",
        definition=FieldDefinition(
            value=(
                "The genome build the file states for the prediction: "
                "hg38."
            ),
            null_meaning=(
                "The file states no genome build for this row."
            ),
        ),
        meaning=Omitted,
    )
    uniprot_id: Field[str] = field(
        name="uniprot_id",
        definition=FieldDefinition(
            value=(
                "The UniProt accession of the protein whose canonical "
                "isoform the predicted transcript encodes."
            ),
            null_meaning=(
                "The file states no UniProt accession for this row."
            ),
        ),
        meaning=Omitted,
    )
    transcript_id: Field[str] = field(
        name="transcript_id",
        definition=FieldDefinition(
            value=(
                "The Ensembl transcript identifier the file states for the "
                "prediction, with its version suffix."
            ),
            null_meaning=(
                "The file states no transcript for this prediction."
            ),
        ),
        meaning=Omitted,
    )
    protein_variant: Field[str] = field(
        name="protein_variant",
        definition=FieldDefinition(
            value=(
                "The single-residue protein change the file states for the "
                "variant on this transcript, as reference residue, "
                "position and alternate residue (V2L)."
            ),
            null_meaning=(
                "The file states no protein change for this prediction."
            ),
        ),
        meaning=Omitted,
    )
    am_pathogenicity: Field[float] = field(
        name="am_pathogenicity",
        definition=FieldDefinition(
            value=(
                "The AlphaMissense pathogenicity score the file states for "
                "the variant on this transcript, in [0, 1]: higher means "
                "more likely pathogenic."
            ),
            null_meaning=(
                "The file states no score for this prediction."
            ),
        ),
        meaning=Omitted,
    )
    am_class: Field[str] = field(
        name="am_class",
        definition=FieldDefinition(
            value=(
                "The AlphaMissense classification the file states for the "
                "variant on this transcript: likely_pathogenic, ambiguous "
                "or likely_benign."
            ),
            null_meaning=(
                "The file states no classification for this prediction."
            ),
        ),
        meaning=Omitted,
    )
