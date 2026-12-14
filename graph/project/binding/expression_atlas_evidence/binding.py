from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.expression_atlas_evidence.node import (
    ExpressionAtlasEvidenceNode,
)
from project.relation.derived.expression_atlas_evidence.relation import (
    ExpressionAtlasEvidence,
)


expression_atlas_evidence_binding = node_binding(
    target=ExpressionAtlasEvidenceNode,
    rows=ExpressionAtlasEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=ExpressionAtlasEvidenceNode(),
    ),
    name="expression_atlas_contrast_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The expression_atlas_evidence relation fulfils the "
                "Expression Atlas evidence use as the platform's record of "
                "the export's differential-expression statements: each row "
                "supplies one evidence record, keyed by the declared gene, "
                "mapped disease, study and contrast composition, covering "
                "every statement the pinned export states; no record here "
                "carries a score, a direction or a resolved disease "
                "identity, because the export states none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 238,857 evidence rows after "
                        "resolving the export through validation and a "
                        "biotype blocklist this slice does not re-run, and "
                        "rescales the stated statistics with constants the "
                        "export does not state; this binding asserts "
                        "242,545 statements as the export states them, and "
                        "its per-record agreement with the release is not "
                        "yet verified."
                    ),
                    Limitation(
                        "The two rows sharing one declared key collapse "
                        "into a single record here; the release's own "
                        "identity carries the same four parts and does the "
                        "same (one published row for that gene, disease "
                        "and study), so neither keeps both statistics."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One differential-expression statement produces one "
                    "evidence record."
                ),
            ),
        ),
    ),
)
