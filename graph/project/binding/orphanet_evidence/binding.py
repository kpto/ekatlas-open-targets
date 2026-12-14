from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.orphanet_evidence.node import OrphanetEvidenceNode
from project.relation.derived.orphanet_evidence.relation import (
    OrphanetEvidence,
)


orphanet_evidence_binding = node_binding(
    target=OrphanetEvidenceNode,
    rows=OrphanetEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=OrphanetEvidenceNode(),
    ),
    name="orphanet_association_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The orphanet_evidence relation fulfils the Orphanet evidence "
                "use as the platform's record of the document's disorder-gene "
                "associations: each row supplies one evidence record, keyed by "
                "the declared OrphaCode, gene symbol, association type name "
                "and status name composition, covering every association the "
                "pinned document states; the release publishes 6,784 Orphanet "
                "evidence rows after excluding association types, dropping "
                "associations whose gene states no Ensembl cross-reference and "
                "deduplicating — scoping this slice does not re-run — so this "
                "binding asserts the document's own 8,503 associations and its "
                "per-record agreement with the release is not yet verified.",
                limitations=(
                    Limitation(
                        "The release publishes 6,784 rows from the 8,503 "
                        "associations the document states, excluding six "
                        "association types, the associations whose gene states "
                        "no Ensembl cross-reference and duplicates; the "
                        "mirror's metrics record 477 invalid, 468 "
                        "unresolved-disease and 9 duplicate rows, routed to an "
                        "unshipped excluded/ partition. This binding asserts "
                        "every association the document states."
                    ),
                    Limitation(
                        "A record for a 'Not yet assessed' status (367 of the "
                        "stated associations) states that the document did not "
                        "assess the pair; the binding carries no score that "
                        "would mark it apart from an assessed one."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One association row produces one evidence record, and "
                    "the declared composition names all 8,503 associations "
                    "the pinned document states without two rows colliding on "
                    "one key."
                ),
            ),
        ),
    ),
)
