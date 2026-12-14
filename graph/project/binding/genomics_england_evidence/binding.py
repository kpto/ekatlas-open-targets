from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.genomics_england_evidence.node import (
    GenomicsEnglandEvidenceNode,
)
from project.relation.derived.genomics_england_evidence.relation import (
    GenomicsEnglandEvidence,
)


genomics_england_evidence_binding = node_binding(
    target=GenomicsEnglandEvidenceNode,
    rows=GenomicsEnglandEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=GenomicsEnglandEvidenceNode(),
    ),
    name="panelapp_gene_panel_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The genomics_england_evidence relation fulfils the "
                "genomics-england evidence use as the platform's record of "
                "PanelApp's gene-list statements: each row supplies one "
                "evidence record, keyed by the declared gene symbol and panel "
                "identifier composition, covering every gene-in-panel entry "
                "the pinned gene list states at every tier it states; no "
                "record here carries a split phenotype, a disease identity "
                "or a score derived from the tier, because the file states "
                "none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 43,053 evidence rows after "
                        "splitting phenotype strings into per-disease rows "
                        "and excluding the red tier and draft panels through "
                        "policies this slice does not re-run; this binding "
                        "asserts the file's 31,665 gene-in-panel entries "
                        "including 8,807 red-tier rows, and its per-record "
                        "agreement with the release is not yet verified."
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