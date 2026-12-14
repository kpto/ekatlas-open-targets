from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.uniprot_literature_evidence.node import (
    UniProtLiteratureEvidenceNode,
)
from project.relation.derived.uniprot_literature_evidence.relation import (
    UniProtLiteratureEvidence,
)


uniprot_literature_evidence_binding = node_binding(
    target=UniProtLiteratureEvidenceNode,
    rows=UniProtLiteratureEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=UniProtLiteratureEvidenceNode(),
    ),
    name="uniprot_literature_curation_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_literature_evidence relation fulfils the "
                "UniProt literature evidence use as the platform's record "
                "of the curation's statements: each row supplies one "
                "evidence record, keyed by the declared protein, mapped "
                "disease, source disease and disease-label composition, "
                "covering every statement the pinned file states; no "
                "record here carries a score, a direction or a resolved "
                "target or disease identity, because the file states none "
                "of them.",
                limitations=(
                    Limitation(
                        "The release publishes 6,396 evidence rows after "
                        "resolving and deduplicating the file through "
                        "validation this slice does not re-run, and stamps "
                        "its confidence categories with scores of 1.0 and "
                        "0.5 the file does not state; this binding asserts "
                        "7,697 statements as the file states them, and its "
                        "per-record agreement with the release is not yet "
                        "verified."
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
