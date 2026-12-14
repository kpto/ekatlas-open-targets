"""Bind the canonical-chromosome transcripts to the transcript record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.transcript.node import TranscriptNode
from project.relation.derived.canonical_chromosome_transcript.relation import (
    CanonicalChromosomeTranscript,
)


transcript_binding = node_binding(
    target=TranscriptNode,
    rows=CanonicalChromosomeTranscript.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.stable_id.alter_rows().drop_null(),
        properties=TranscriptNode(),
    ),
    name="canonical_chromosome_transcript_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The canonical_chromosome_transcript relation fulfils the "
                "transcript use as the platform's index entry: each row "
                "supplies one transcript record, keyed by the ENST stable "
                "identifier, covering every transcript the pinned snapshot "
                "states for a canonical-chromosome gene; a transcript without "
                "a stable identifier supplies no record.",
            ),
            claims=(
                Claim(
                    "One canonical-chromosome transcript row produces one "
                    "transcript record.",
                ),
            ),
        ),
    ),
)