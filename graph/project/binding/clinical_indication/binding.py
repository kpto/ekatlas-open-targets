"""Bind the clinical-report pairs to the indication record."""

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

from project.graph.clinical_indication.node import ClinicalIndicationNode
from project.relation.derived.clinical_indication_pairs.relation import (
    ClinicalIndicationPairs,
)

pair_key: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


clinical_indication_binding = node_binding(
    target=ClinicalIndicationNode,
    rows=ClinicalIndicationPairs.row_source(),
    bind=lambda row: NodeValues(
        build_key=pair_key(
            row.drug_id,
            value_expression("|"),
            row.disease_id,
        ),
        properties=ClinicalIndicationNode(
            studies=row.studies,
        ),
    ),
    name="clinical_report_pairs",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The clinical_indication_pairs relation fulfils the "
                "clinical-indication use as the platform's record of "
                "drug-disease pairs: each pair supplies one indication "
                "record, keyed by the declared composition of the drug "
                "and disease accessions the pinned mapping states and "
                "carrying the deduplicated studies whose links support "
                "the pair; the release publishes 67,972 indication pairs "
                "from all providers' reports, so this binding asserts "
                "the mapping's own 52,161 pairs, and the difference — "
                "providers the mirror stages unreadably, the release's "
                "quality-control exclusions and stage policy — is stated, "
                "not reconciled.",
                limitations=(
                    Limitation(
                        "The release keys an indication pair by a hash of "
                        "the two accessions and carries a maximum "
                        "clinical stage ranked by a policy table the "
                        "staged assets do not state; neither the hash nor "
                        "the stage is reproduced here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One pair row produces one indication record, and the "
                    "declared composition names all 52,161 pairs the "
                    "pinned mapping states without two rows colliding on "
                    "one key."
                ),
            ),
        ),
    ),
)
