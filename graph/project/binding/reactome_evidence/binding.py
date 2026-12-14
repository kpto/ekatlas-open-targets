from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.reactome_evidence.node import ReactomeEvidenceNode
from project.relation.derived.reactome_evidence.relation import (
    ReactomeEvidence,
)


reactome_evidence_binding = node_binding(
    target=ReactomeEvidenceNode,
    rows=ReactomeEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=ReactomeEvidenceNode(),
    ),
    name="reactome_curated_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_evidence relation fulfils the Reactome "
                "evidence use as the platform's record of the curation's "
                "statements: each row supplies one evidence record, keyed "
                "by the declared protein, mapped disease, source disease, "
                "reaction and target-modulation composition, covering "
                "every statement the pinned file states; no record here "
                "carries a score, a direction or a resolved target or "
                "disease identity, because the file states none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 10,749 evidence rows after "
                        "resolving the file's accessions and validating "
                        "disease and target through mappings this slice "
                        "does not re-run, and stamps every published row "
                        "with a constant score the file does not state; "
                        "this binding asserts 11,492 statements as the "
                        "file states them, and its per-record agreement "
                        "with the release is not yet verified."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One curated statement produces one evidence record."
                ),
            ),
        ),
    ),
)
