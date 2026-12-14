from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.cancer_gene_census_evidence.node import (
    CancerGeneCensusEvidenceNode,
)
from project.relation.derived.cancer_gene_census_evidence.relation import (
    CancerGeneCensusEvidence,
)


cancer_gene_census_evidence_binding = node_binding(
    target=CancerGeneCensusEvidenceNode,
    rows=CancerGeneCensusEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=CancerGeneCensusEvidenceNode(),
    ),
    name="cancer_gene_census_statement_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cancer_gene_census_evidence relation fulfils the cancer "
                "gene census evidence use as the platform's record of the "
                "archive's statements: each row supplies one evidence "
                "record, keyed by the declared gene, mapped MONDO, "
                "datasource and study identifier composition, covering every "
                "statement the pinned archive states; rows sharing a "
                "composition supply records that collide on one key, and no "
                "record here carries a direction or a per-consequence sample "
                "count, because the relation carries neither.",
                limitations=(
                    Limitation(
                        "The release publishes 74,341 evidence rows after "
                        "validating the archive's targets and diseases "
                        "through mappings this slice does not re-run; this "
                        "binding asserts the archive's 82,074 statements as "
                        "stated, and its per-record agreement with the "
                        "release is not yet verified."
                    ),
                    Limitation(
                        "The declared composition names 75,409 of the 82,074 "
                        "statements: the 6,665 rows sharing a composition "
                        "are not distinguishable in this binding."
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