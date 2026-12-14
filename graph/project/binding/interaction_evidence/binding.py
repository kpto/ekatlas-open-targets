from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.interaction_evidence.node import InteractionEvidenceNode
from project.relation.derived.interaction_evidence.relation import (
    InteractionEvidence,
)


interaction_evidence_binding = node_binding(
    target=InteractionEvidenceNode,
    rows=InteractionEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=InteractionEvidenceNode(),
    ),
    name="stated_interaction_evidence",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interaction_evidence relation fulfils the evidence "
                "use as the platform's record of the evidence the pinned "
                "sources give for their interactions: each evidence row "
                "supplies one evidence record, keyed by the declared "
                "composition of source, both interactor identities, the "
                "stated interaction identifier, the detection method and "
                "the publication, covering every evidence entry the "
                "export states and every positive channel the STRING "
                "files state; entries stated without both interactor "
                "identities supply no record, identically-stated entries "
                "share one declared key, and no record carries the "
                "participant-level methods, the tissue sub-record or a "
                "channel-to-MI mapping this slice does not declare.",
                limitations=(
                    Limitation(
                        "The release publishes 22,620,749 evidence rows "
                        "with no primary key, after duplicating the "
                        "export's entries per reverse direction and "
                        "rescaling its scores; this binding asserts "
                        "21,770,215 records — the sources' own entries "
                        "and channels, stated as they are, 558 of them "
                        "sharing their declared key with another — a "
                        "coverage difference a consumer must be told.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One evidence row produces one evidence record."
                ),
            ),
        ),
    ),
)