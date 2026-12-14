"""The variant identifiers the pinned UniProt variants file states.

The slice reads only the identifier: the file's evidence fields (disease,
target, literature) are outside this slice, and the file states no row
identity, so the relation states no contract. The variant index that unions
the three present sources carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.uniprot_variants import UniProtVariants


class UniProtVariantIdentifiers(SourceRelation[UniProtVariants]):
    options = SourceRelationOptions(
        name="uniprot_variant_identifiers",
        contract=Omitted,
    )

    variant_id: Field[str] = field(
        name="variantId",
        definition=FieldDefinition(
            value=(
                "The variant identifier the source states as the coordinate "
                "composition: chromosome, position, reference and alternate "
                "allele joined by underscores."
            ),
            null_meaning=(
                "The source states no variant identifier for this row."
            ),
        ),
        meaning=Omitted,
    )