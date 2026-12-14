"""The scored-entry join mechanics: compendium entries whose gene symbol
resolves, flat under one meaning."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.derived.gene_symbol_resolution.relation import (
    GeneSymbolResolution,
)
from project.relation.derived.intogen_driver_evidence.relation import (
    IntogenDriverEvidence,
)

resolved_evidence = IntogenDriverEvidence.row_source().join(
    GeneSymbolResolution.row_source(),
    on=lambda evidence, resolution: (
        evidence.symbol.alter_rows().drop_null(),
        resolution.symbol,
    ),
    how="inner",
)


class IntogenResolvedEvidence(Stage(resolved_evidence)):
    options = StageOptions(
        name="intogen_resolved_evidence",
        definition=Definition(
            grain=(
                "one row per compendium entry whose gene symbol resolves "
                "within the platform's identities"
            ),
            identity=("evidence_key",),
        ),
    )

    evidence_key = computed_field(
        resolved_evidence.shape.left.extract(
            lambda evidence: evidence.evidence_key,
        ).alter_rows().drop_null(),
        meaning=Omitted,
    )
    cancer_type = computed_field(
        resolved_evidence.shape.left.extract(
            lambda evidence: evidence.cancer_type,
        ).alter_rows().drop_null(),
        meaning=Omitted,
    )
    qvalue_combination = computed_field(
        resolved_evidence.shape.left.extract(
            lambda evidence: evidence.qvalue_combination,
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        resolved_evidence.shape.right.extract(
            lambda resolution: resolution.ensembl_gene_id,
        ),
        meaning=Omitted,
    )
