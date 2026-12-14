from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.intogen_evidence.node import IntogenEvidenceNode
from project.relation.derived.intogen_driver_evidence.relation import (
    IntogenDriverEvidence,
)


intogen_evidence_binding = node_binding(
    target=IntogenEvidenceNode,
    rows=IntogenDriverEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=IntogenEvidenceNode(),
    ),
    name="intogen_compendium_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The intogen_driver_evidence relation fulfils the IntOGen "
                "evidence use as the platform's record of the compendium's "
                "driver-gene statements: each row supplies one evidence "
                "record, keyed by the gene symbol, cohort and cancer type "
                "composition the relation declares, covering every entry "
                "the pinned compendium states; an entry the file states "
                "without one of the composition's parts supplies no "
                "record, and no record here carries a resolved target or "
                "disease identity, a rescaled score or a direction, "
                "because the compendium states none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 4,223 IntOGen evidence rows "
                        "after resolving genes and cancer types through "
                        "mappings this slice does not re-run; this binding "
                        "asserts 4,478, a net over-assertion whose "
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
