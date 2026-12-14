"""The transcripts the pinned Ensembl human core dump states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.ensembl_human_core import EnsemblHumanCore


class EnsemblTranscript(SourceRelation[EnsemblHumanCore]):
    options = SourceRelationOptions(
        name="ensembl_transcript",
        contract=Contract(
            definition=Definition(
                grain="one row per transcript in the Ensembl human core dump",
                identity=("stable_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the transcript index its source rows: every "
                    "transcript the pinned Ensembl human core database states, "
                    "with the biotype, position, gene row and stable "
                    "identifier the dump gives it.",
                    limitations=(
                        Limitation(
                            "Columns are positional in the dump's table "
                            "order; the decoder assigns the declared names by "
                            "position, and the dump's null is backslash-N."
                        ),
                        Limitation(
                            "A transcript's gene row may be absent; the dump "
                            "states such transcripts without a gene, and "
                            "nothing here supplies one."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The dump states one row per internal transcript "
                        "identifier; the stable identifier is the ENST "
                        "accession where the dump names one.",
                    ),
                ),
            ),
        ),
    )

    transcript_id: Field[int] = field(
        definition=FieldDefinition("The dump's internal transcript identifier."),
        meaning=Omitted,
    )
    gene_id: Field[int] = field(
        definition=FieldDefinition("The dump's internal gene row, when stated."),
        meaning=Omitted,
    )
    analysis_id: Field[int] = field(
        definition=FieldDefinition("The analysis that created the transcript row."),
        meaning=Omitted,
    )
    seq_region_id: Field[int] = field(
        definition=FieldDefinition("The sequence region the transcript lies on."),
        meaning=Omitted,
    )
    seq_region_start: Field[int] = field(
        definition=FieldDefinition("The transcript's start on its region."),
        meaning=Omitted,
    )
    seq_region_end: Field[int] = field(
        definition=FieldDefinition("The transcript's end on its region."),
        meaning=Omitted,
    )
    seq_region_strand: Field[int] = field(
        definition=FieldDefinition("The transcript's strand on its region."),
        meaning=Omitted,
    )
    display_xref_id: Field[int] = field(
        definition=FieldDefinition("The transcript's display cross-reference row."),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=FieldDefinition("The database that contributed the transcript."),
        meaning=Omitted,
    )
    biotype: Field[str] = field(
        definition=FieldDefinition("The transcript biotype as Ensembl states it."),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition("The transcript's description as Ensembl states it."),
        meaning=Omitted,
    )
    is_current: Field[int] = field(
        definition=FieldDefinition("Whether the transcript row is the current one."),
        meaning=Omitted,
    )
    canonical_translation_id: Field[int] = field(
        definition=FieldDefinition("The dump's internal canonical translation row."),
        meaning=Omitted,
    )
    stable_id: Field[str] = field(
        definition=FieldDefinition("The transcript's ENST stable identifier."),
        meaning=Omitted,
    )
    version: Field[int] = field(
        definition=FieldDefinition("The stable identifier's version."),
        meaning=Omitted,
    )
    created_date: Field[str] = field(
        definition=FieldDefinition("When the dump row was created."),
        meaning=Omitted,
    )
    modified_date: Field[str] = field(
        definition=FieldDefinition("When the dump row was last modified."),
        meaning=Omitted,
    )