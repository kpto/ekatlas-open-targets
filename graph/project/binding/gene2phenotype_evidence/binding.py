from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.gene2phenotype_evidence.node import (
    Gene2PhenotypeEvidenceNode,
)
from project.relation.derived.gene2phenotype_evidence.relation import (
    Gene2PhenotypeEvidence,
)


gene2phenotype_evidence_binding = node_binding(
    target=Gene2PhenotypeEvidenceNode,
    rows=Gene2PhenotypeEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.g2p_id.alter_rows().drop_null(),
        properties=Gene2PhenotypeEvidenceNode(),
    ),
    name="gene2phenotype_panel_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gene2phenotype_evidence relation fulfils the "
                "Gene2Phenotype evidence use as the platform's record of "
                "the consortium's curation entries: each row supplies one "
                "evidence record, keyed by the Gene2Phenotype accession "
                "the files state, covering every distinct entry the seven "
                "pinned panel files state; an entry curated for several "
                "panels is repeated in each of those files and supplies "
                "one record, not one per panel, and no record here carries "
                "a resolved target or disease identity or a score derived "
                "from the confidence category.",
                limitations=(
                    Limitation(
                        "The release publishes 4,905 Gene2Phenotype "
                        "evidence rows; the pinned files state 5,016 rows "
                        "that collapse to 3,856 distinct entries, so the "
                        "release's row population is neither the files' "
                        "rows nor the distinct entries, and its "
                        "per-record agreement with this binding is not "
                        "yet verified."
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
