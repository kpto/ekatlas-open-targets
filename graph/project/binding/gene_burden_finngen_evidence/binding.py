from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.gene_burden_finngen_evidence.node import (
    GeneBurdenFinngenEvidenceNode,
)
from project.relation.derived.gene_burden_finngen_evidence.relation import (
    GeneBurdenFinngenEvidence,
)


gene_burden_finngen_evidence_binding = node_binding(
    target=GeneBurdenFinngenEvidenceNode,
    rows=GeneBurdenFinngenEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=GeneBurdenFinngenEvidenceNode(),
    ),
    name="finngen_variant_phenotype_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gene_burden_finngen_evidence relation fulfils the "
                "gene-burden evidence use as the platform's record of "
                "FinnGen's variant-phenotype statements: each row supplies "
                "one evidence record, keyed by the declared phenotype code "
                "and variant identifier composition, covering every "
                "association the pinned file states at every statistic it "
                "states; no record here carries a significance flag, a "
                "disease identity or a direction, because the file states "
                "none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 55,959 gene-burden evidence "
                        "rows across nine sub-sources, FinnGen contributing "
                        "498 of them after a significance policy this slice "
                        "does not re-run; this binding asserts the pinned "
                        "file's 9,027,551 associations as stated, and its "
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