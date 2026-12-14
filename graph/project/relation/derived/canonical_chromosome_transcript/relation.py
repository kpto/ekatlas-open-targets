"""The transcripts of the canonical-chromosome gene universe."""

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

from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)
from project.relation.source.ensembl_transcript import EnsemblTranscript

transcript_rows = EnsemblTranscript.row_source().join(
    CanonicalChromosomeGene.row_source(),
    on=lambda transcript, gene: (transcript.gene_id, gene.gene_id),
    how="inner",
)


class CanonicalChromosomeTranscript(DerivedRelation(transcript_rows)):
    options = DerivedRelationOptions(
        name="canonical_chromosome_transcript",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per transcript the pinned dump states for a gene "
                    "on a canonical human chromosome"
                ),
                identity=("stable_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the transcript index's universe: every transcript "
                    "the pinned snapshot states for a gene on a canonical "
                    "human chromosome, named by the ENST identifier the dump "
                    "gives it.",
                    limitations=(
                        Limitation(
                            "A transcript whose gene row is absent, or whose "
                            "gene lies outside the canonical-chromosome "
                            "scope, is outside this universe; the scope is "
                            "the gene universe's, joined here rather than "
                            "restated."
                        ),
                        Limitation(
                            "A transcript's presence states index membership; "
                            "it asserts nothing about the transcript's "
                            "function, canonical status or clinical "
                            "relevance."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one transcript of one canonical-chromosome "
                        "gene; the ENST stable identifier names it.",
                    ),
                ),
            ),
        ),
    )

    stable_id = computed_field(
        transcript_rows.shape.left.extract(lambda t: t.stable_id),
        definition=FieldDefinition("The transcript's ENST stable identifier."),
        meaning=Omitted,
    )