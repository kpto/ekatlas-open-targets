from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.eva_evidence.node import EvaEvidenceNode
from project.relation.derived.eva_evidence.relation import EvaEvidence


eva_evidence_binding = node_binding(
    target=EvaEvidenceNode,
    rows=EvaEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=EvaEvidenceNode(),
    ),
    name="eva_disease_variant_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The eva_evidence relation fulfils the ClinVar evidence use "
                "as the platform's record of the pinned EVA export's "
                "statements: each row supplies one evidence record, keyed by "
                "the declared datasource, ClinVar record, ClinVar variant, "
                "Ensembl gene and mapped MONDO composition, covering every "
                "row the file states under either of its two datasource "
                "labels; rows sharing a composition supply records that "
                "collide on one key, and no record here carries a score, a "
                "direction or a mapping of its own, because the file states "
                "none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 3,670,754 germline and 8,875 "
                        "somatic evidence rows after resolving and "
                        "deduplicating the export through validation this "
                        "slice does not re-run; this binding asserts "
                        "4,228,796 rows as the file states them, and its "
                        "per-record agreement with the release is not yet "
                        "verified."
                    ),
                    Limitation(
                        "The declared composition names 4,227,767 of the "
                        "4,228,796 rows: the 1,029 rows sharing a "
                        "composition are not distinguishable in this "
                        "binding."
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