from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.impc_evidence.node import ImpcEvidenceNode
from project.relation.derived.impc_evidence.relation import ImpcEvidence


impc_evidence_binding = node_binding(
    target=ImpcEvidenceNode,
    rows=ImpcEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=ImpcEvidenceNode(),
    ),
    name="impc_model_disease_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The impc_evidence relation fulfils the animal-model "
                "evidence use as the platform's record of IMPC's similarity "
                "statements: each row supplies one evidence record, keyed by "
                "the declared model, disease and marker identifier "
                "composition, covering every model-disease statement the "
                "pinned file states at every similarity it states; no record "
                "here carries a human gene resolution, a phenotype match, a "
                "literature citation or a cutoff, because none of them is "
                "re-run here.",
                limitations=(
                    Limitation(
                        "The release publishes 893,414 evidence rows after "
                        "dropping models below a score cutoff, deduplicating "
                        "to the strongest model per gene-disease pair and "
                        "mapping mouse genes to human genes through steps "
                        "this slice does not re-run; this binding asserts "
                        "the file's 5,219,733 statements as stated, and its "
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