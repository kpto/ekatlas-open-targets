from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.project_score_evidence.node import ProjectScoreEvidenceNode
from project.relation.derived.project_score_evidence.relation import (
    ProjectScoreEvidence,
)


project_score_evidence_binding = node_binding(
    target=ProjectScoreEvidenceNode,
    rows=ProjectScoreEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=ProjectScoreEvidenceNode(),
    ),
    name="project_score_disease_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The project_score_evidence relation fulfils the CRISPR "
                "evidence use as the platform's record of ProjectScore's "
                "disease associations: each row supplies one evidence "
                "record, keyed by the declared gene symbol and EFO disease "
                "identifier composition, covering every association the "
                "pinned file states; no record here carries a rescaled "
                "score, a literature citation or a direction, because the "
                "file states none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 517 evidence rows after "
                        "validating the file's targets and diseases through "
                        "mappings this slice does not re-run; this binding "
                        "asserts the file's 713 entries as stated, and its "
                        "per-record agreement with the release is not yet "
                        "verified."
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