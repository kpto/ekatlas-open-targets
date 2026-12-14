"""Bind the target-drug pairs to the clinical-target record."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Operation,
    Purpose,
    Selection,
    node_binding,
    value_expression,
)

from project.graph.clinical_target.node import ClinicalTargetNode
from project.relation.derived.clinical_target_pairs.relation import (
    ClinicalTargetPairs,
)

pair_key: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


clinical_target_binding = node_binding(
    target=ClinicalTargetNode,
    rows=ClinicalTargetPairs.row_source(),
    bind=lambda row: NodeValues(
        build_key=pair_key(
            row.drug_id,
            value_expression("|"),
            row.target_id,
        ),
        properties=ClinicalTargetNode(
            diseases=row.diseases,
            studies=row.studies,
        ),
    ),
    name="clinical_target_pairs",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The clinical_target_pairs relation fulfils the "
                "clinical-target use as the platform's record of "
                "target-drug pairs: each pair supplies one record, keyed "
                "by the declared composition of the ChEMBL drug accession "
                "and the Ensembl gene accession the relations state and "
                "carrying the diseases and studies the pinned mapping "
                "states for the pair's drug; the release publishes 17,280 "
                "pairs from its published mechanism dataset under "
                "quality-control exclusions and a stage-rank policy, so "
                "this binding asserts the candidate regime's 10,759 pairs, "
                "a different claim from the release's publication, and the "
                "difference is stated, not reconciled.",
                limitations=(
                    Limitation(
                        "The release keys a pair by a hash of the two "
                        "accessions concatenated without separator and "
                        "carries a maximum clinical stage ranked by a "
                        "drug-level stage-rank table the staged assets do "
                        "not state; neither the hash nor the stage is "
                        "reproduced here.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One pair row produces one clinical-target record, and "
                    "the declared composition names all 10,759 pairs the "
                    "platform's relations jointly state without two rows "
                    "colliding on one key.",
                ),
            ),
        ),
    ),
)
