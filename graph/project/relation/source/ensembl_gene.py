"""The genes the pinned Ensembl human core dump states."""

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


class EnsemblGene(SourceRelation[EnsemblHumanCore]):
    options = SourceRelationOptions(
        name="ensembl_gene",
        contract=Contract(
            definition=Definition(
                grain="one row per gene in the Ensembl human core dump",
                identity=("stable_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the gene universe its source rows: every gene the "
                    "pinned Ensembl human core database states, with the "
                    "biotype, position and stable identifier the dump gives "
                    "it.",
                    limitations=(
                        Limitation(
                            "The dump states every gene it contains, including "
                            "genes on patch, scaffold and alternative "
                            "sequence regions; scoping to canonical "
                            "chromosomes is not the source's claim."
                        ),
                        Limitation(
                            "Columns are positional in the dump's table "
                            "order; the decoder assigns the declared names "
                            "by position, and the dump's null is backslash-N."
                        ),
                        Limitation(
                            "The dump's internal integer identifiers are the "
                            "dump's own; only the stable identifier names a "
                            "gene across sources."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The dump states one row per internal gene "
                        "identifier; the stable identifier is present wherever "
                        "the dump names the gene."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[int] = field(
        definition=FieldDefinition("The dump's internal gene identifier."),
        meaning=Omitted,
    )
    biotype: Field[str] = field(
        definition=FieldDefinition("The gene biotype as Ensembl states it."),
        meaning=Omitted,
    )
    analysis_id: Field[int] = field(
        definition=FieldDefinition("The analysis that created the gene row."),
        meaning=Omitted,
    )
    seq_region_id: Field[int] = field(
        definition=FieldDefinition("The sequence region the gene lies on."),
        meaning=Omitted,
    )
    seq_region_start: Field[int] = field(
        definition=FieldDefinition("The gene's start on its sequence region."),
        meaning=Omitted,
    )
    seq_region_end: Field[int] = field(
        definition=FieldDefinition("The gene's end on its sequence region."),
        meaning=Omitted,
    )
    seq_region_strand: Field[int] = field(
        definition=FieldDefinition("The gene's strand on its sequence region."),
        meaning=Omitted,
    )
    display_xref_id: Field[int] = field(
        definition=FieldDefinition("The gene's display cross-reference row."),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=FieldDefinition("The database that contributed the gene."),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition("The gene's description as Ensembl states it."),
        meaning=Omitted,
    )
    is_current: Field[int] = field(
        definition=FieldDefinition("Whether the gene row is the current one."),
        meaning=Omitted,
    )
    canonical_transcript_id: Field[int] = field(
        definition=FieldDefinition("The dump's internal canonical transcript row."),
        meaning=Omitted,
    )
    stable_id: Field[str] = field(
        definition=FieldDefinition("The gene's Ensembl stable identifier."),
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