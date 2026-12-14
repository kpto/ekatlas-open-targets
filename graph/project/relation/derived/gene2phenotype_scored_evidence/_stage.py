"""The scored-entry join mechanics: curation entries whose gene symbol
resolves, flat under one meaning."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.derived.gene2phenotype_evidence.relation import (
    Gene2PhenotypeEvidence,
)
from project.relation.derived.gene_symbol_resolution.relation import (
    GeneSymbolResolution,
)

resolved_evidence = Gene2PhenotypeEvidence.row_source().join(
    GeneSymbolResolution.row_source(),
    on=lambda evidence, resolution: (
        evidence.gene_symbol.alter_rows().drop_null(),
        resolution.symbol,
    ),
    how="inner",
)


class Gene2PhenotypeResolvedEvidence(Stage(resolved_evidence)):
    options = StageOptions(
        name="g2p_resolved_evidence",
        definition=Definition(
            grain=(
                "one row per curation entry whose gene symbol resolves "
                "within the platform's identities"
            ),
            identity=("g2p_id",),
        ),
    )

    g2p_id = computed_field(
        resolved_evidence.shape.left.extract(
            lambda evidence: evidence.g2p_id,
        ).alter_rows().drop_null(),
        name="g2p_id",
        meaning=Omitted,
    )
    confidence = computed_field(
        resolved_evidence.shape.left.extract(
            lambda evidence: evidence.confidence,
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        resolved_evidence.shape.right.extract(
            lambda resolution: resolution.ensembl_gene_id,
        ),
        meaning=Omitted,
    )
