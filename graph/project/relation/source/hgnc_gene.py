"""The gene records the pinned HGNC catalogue states.

The slice reads the symbol and the Ensembl gene identifier only; the
resolution relation that maps the symbols carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.hgnc_complete_set import HgncCompleteSet


class HgncGene(SourceRelation[HgncCompleteSet]):
    options = SourceRelationOptions(
        name="hgnc_gene",
        contract=Omitted,
    )

    symbol: Field[str] = field(
        name="symbol",
        definition=FieldDefinition(
            value="The gene symbol the catalogue states for the record.",
            null_meaning="The catalogue states no gene symbol for this record.",
        ),
        meaning=Omitted,
    )
    ensembl_gene_id: Field[str] = field(
        name="ensembl_gene_id",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the catalogue states for the "
                "record."
            ),
            null_meaning=(
                "The catalogue states no Ensembl gene identifier for this "
                "record."
            ),
        ),
        meaning=Omitted,
    )
