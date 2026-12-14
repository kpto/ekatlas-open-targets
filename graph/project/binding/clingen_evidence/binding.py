from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.clingen_evidence.node import ClingenEvidenceNode
from project.relation.derived.clingen_evidence.relation import ClingenEvidence


clingen_evidence_binding = node_binding(
    target=ClingenEvidenceNode,
    rows=ClingenEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=ClingenEvidenceNode(),
    ),
    name="clingen_curation_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The clingen_evidence relation fulfils the ClinGen evidence "
                "use as the platform's record of the download's curation "
                "statements: each row supplies one evidence record, keyed by "
                "the declared gene symbol, MONDO identifier, expert panel and "
                "mode of inheritance composition, covering every curation "
                "entry the pinned download states; the release publishes "
                "4,106 ClinGen evidence rows after the validation this slice "
                "does not re-run, while the pinned download states 3,733 "
                "entries — a smaller snapshot than the published count was "
                "drawn from — so this binding asserts the file's own 3,733 "
                "records and its per-record agreement with the release is not "
                "yet verified.",
                limitations=(
                    Limitation(
                        "The release's published count (4,106) exceeds the "
                        "pinned download's stated entries (3,733) by 373, and "
                        "the mirror's metrics record 104 invalid, 98 "
                        "unresolved-disease and 6 unresolved-target ClinGen "
                        "rows that the release routes to an unshipped "
                        "excluded/ partition; this binding asserts only what "
                        "the pinned file states."
                    ),
                    Limitation(
                        "A record for a 'Refuted', 'Disputed' or 'No Known "
                        "Disease Relationship' classification states that the "
                        "curation stated the relationship absent or contested "
                        "— it is not support, and the binding carries no "
                        "score that would mark the difference."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One curation row produces one evidence record, and the "
                    "declared composition names all 3,733 entries the pinned "
                    "file states without two rows colliding on one key."
                ),
            ),
        ),
    ),
)
