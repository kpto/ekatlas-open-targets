"""Bind the drug index to the drug record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.drug.node import DrugNode
from project.relation.derived.drug_index.relation import DrugIndex


drug_binding = node_binding(
    target=DrugNode,
    rows=DrugIndex.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.molecule_id,
        properties=DrugNode(),
    ),
    name="drug_index_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_index relation fulfils the drug use as the "
                "platform's drug index entry: each row supplies one drug "
                "record, keyed by the ChEMBL accession, covering every "
                "molecule the pinned intermediate states for which a "
                "declared criterion holds; a molecule failing every "
                "declared criterion, or one the intermediate does not "
                "state, supplies no record, and a molecule the "
                "consortium's policy names only through the absent "
                "AACT-mechanism or chemical-probe criterion supplies no "
                "record here."
            ),
            claims=(
                Claim(
                    "One drug index row produces one drug record."
                ),
            ),
        ),
    ),
)