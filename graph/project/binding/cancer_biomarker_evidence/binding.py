from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.cancer_biomarker_evidence.node import (
    CancerBiomarkerEvidenceNode,
)
from project.relation.derived.cancer_biomarker_evidence.relation import (
    CancerBiomarkerEvidence,
)


cancer_biomarker_evidence_binding = node_binding(
    target=CancerBiomarkerEvidenceNode,
    rows=CancerBiomarkerEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=CancerBiomarkerEvidenceNode(),
    ),
    name="cancer_biomarker_association_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cancer_biomarker_evidence relation fulfils the cancer "
                "biomarker evidence use as the platform's record of the "
                "biomarker curation's associations: each distinct row "
                "supplies one evidence record, keyed by the declared "
                "biomarker, gene, tumour type, drug and alteration "
                "composition, covering every distinct association the pinned "
                "file states; rows sharing a composition supply records that "
                "collide on one key, and no record here carries a score, a "
                "split alteration list or a resolved disease identity, "
                "because the file states none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 1,302 evidence rows after "
                        "splitting the file's lists and resolving tumour "
                        "types and drugs through reference files this slice "
                        "does not re-run; this binding asserts 1,441 distinct "
                        "associations as the file states them, and its "
                        "per-record agreement with the release is not yet "
                        "verified."
                    ),
                    Limitation(
                        "The declared composition names 981 of the 1,441 "
                        "distinct associations: the 460 rows sharing a "
                        "composition are not distinguishable in this "
                        "binding."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One distinct evidence row produces one evidence record."
                ),
            ),
        ),
    ),
)