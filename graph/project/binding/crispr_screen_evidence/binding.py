from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.crispr_screen_evidence.node import CrisprScreenEvidenceNode
from project.relation.derived.crispr_screen_evidence.relation import (
    CrisprScreenEvidence,
)


crispr_screen_evidence_binding = node_binding(
    target=CrisprScreenEvidenceNode,
    rows=CrisprScreenEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=(
            row.study.alter_rows().drop_null()
            .append("|")
            .append(row.gene.alter_rows().drop_null())
            .append("|")
            .append(row.tss.alter_rows().drop_null())
            .append("|")
            .append(row.phenotype_score.alter_rows().drop_null().to_string())
        ),
        properties=CrisprScreenEvidenceNode(),
    ),
    name="crispr_screen_hit_call_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The crispr_screen_evidence relation fulfils the CRISPR "
                "screen evidence use as the platform's record of CRISPRbrain "
                "hit calls: each row supplies one evidence record, keyed by "
                "the declared study name, gene, TSS identifier and phenotype "
                "score composition, covering every hit call the 45 pinned "
                "hit-list files state; no record here carries a disease, a "
                "rescaled score or a literature citation, because the files "
                "state none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 21,631 evidence rows: of the "
                        "479,513 rows the files state it keeps the 30,237 "
                        "Positive and Negative Hit rows, keeps the 18,711 of "
                        "those in the 23 studies its curated mapping covers, "
                        "expands multi-disease mappings to 23,495 and drops "
                        "rows whose targets it cannot resolve; this binding "
                        "asserts the files' rows as stated, and its "
                        "per-record agreement with the release is not yet "
                        "verified."
                    ),
                    Limitation(
                        "The 32 key-sharing groups (65 rows, all Non-Hit) "
                        "collapse into 32 records here; the files state no "
                        "tie-breaker."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One hit-call row produces one CRISPR screen evidence "
                    "record."
                ),
            ),
        ),
    ),
)