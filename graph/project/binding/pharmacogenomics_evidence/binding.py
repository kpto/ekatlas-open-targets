from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.pharmacogenomics_evidence.node import (
    PharmacogenomicsEvidenceNode,
)
from project.relation.derived.clinpgx_drug_resolutions.relation import (
    ClinpgxDrugResolutions,
)


pharmacogenomics_evidence_binding = node_binding(
    target=PharmacogenomicsEvidenceNode,
    rows=ClinpgxDrugResolutions.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.evidence_key,
        properties=PharmacogenomicsEvidenceNode(),
    ),
    name="clinpgx_annotation_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The clinpgx_drug_resolutions relation fulfils the "
                "pharmacogenomics evidence use as the platform's record "
                "of the ClinPGx drug-response annotations: each row "
                "supplies one evidence record, keyed by the declared "
                "composition of the annotation's statement key, the drug "
                "name and the resolved accession, covering every "
                "annotation × curated-reading × drug-mention row the "
                "pinned file and lookup state; the release publishes "
                "33,485 rows after parsing genotype identifiers into "
                "variant identities per alternate allele and replacing "
                "ClinPGx's phenotype text with the curated reading, "
                "while this binding asserts the stated annotation grain "
                "without the variant explosion and keeps ClinPGx's own "
                "phenotype text — a measured row-count difference by "
                "declared design, and no record here carries a "
                "direct-target flag or a resolved variant identity."
            ),
            claims=(
                Claim(
                    "One resolution row produces one evidence record."
                ),
            ),
        ),
    ),
)
