from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.drug_mechanism_evidence.node import DrugMechanismEvidenceNode
from project.relation.derived.mechanism_candidates.relation import (
    MechanismCandidates,
)


drug_mechanism_evidence_binding = node_binding(
    target=DrugMechanismEvidenceNode,
    rows=MechanismCandidates.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=DrugMechanismEvidenceNode(),
    ),
    name="mechanism_candidate_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The mechanism_candidates relation fulfils the "
                "drug-mechanism evidence use as the platform's record of "
                "the candidate extraction's statements: each row supplies "
                "one evidence record, keyed by the declared composition "
                "of the candidate's regime, quote document, parent "
                "accession, mechanism text, statement type and quote, "
                "covering every candidate statement the pinned "
                "intermediate states; the release publishes 8,526 "
                "mechanism rows — these candidates gated by confidence "
                "and stage policy this slice does not re-derive, mixed "
                "with curated ChEMBL mechanisms this graph does not "
                "decode — so this binding asserts 10,890 candidate "
                "statements, a different claim from the release's "
                "publication, and a record here is no release-published "
                "mechanism."
            ),
            claims=(
                Claim(
                    "One candidate row produces one evidence record."
                ),
            ),
        ),
    ),
)
