from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.uniprot_variant_evidence.node import (
    UniProtVariantEvidenceNode,
)
from project.relation.derived.uniprot_variant_evidence.relation import (
    UniProtVariantEvidence,
)


uniprot_variant_evidence_binding = node_binding(
    target=UniProtVariantEvidenceNode,
    rows=UniProtVariantEvidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key.alter_rows().drop_null(),
        properties=UniProtVariantEvidenceNode(),
    ),
    name="uniprot_variant_curation_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_variant_evidence relation fulfils the UniProt "
                "variants evidence use as the platform's record of the "
                "curation's statements: each distinct row supplies one "
                "evidence record, keyed by the declared protein, mapped "
                "MONDO, source disease, variant, rs identifier and "
                "publications composition, covering every distinct statement "
                "the pinned file states; rows sharing a composition supply "
                "records that collide on one key, and no record here carries "
                "a score, a direction or a mapping of its own, because the "
                "file states none of them.",
                limitations=(
                    Limitation(
                        "The release publishes 34,765 evidence rows after "
                        "resolving and deduplicating the file through "
                        "validation this slice does not re-run; this binding "
                        "asserts 39,844 distinct statements as the file "
                        "states them, and its per-record agreement with the "
                        "release is not yet verified."
                    ),
                    Limitation(
                        "The declared composition names 39,817 of the 39,844 "
                        "distinct statements: the 27 rows sharing a "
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