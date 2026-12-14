"""The variant identifiers the pinned credible-set variant index states.

The slice reads only the identifier: the index's statistical fields are
outside this slice. The index does state a row identity — the credible-set
and variant identifiers jointly — but this relation names only the variant
identifier, so it states no contract; the variant index that unions the three
present sources carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.credible_set_variant import CredibleSetVariant


class CredibleSetVariantIdentifiers(SourceRelation[CredibleSetVariant]):
    options = SourceRelationOptions(
        name="credible_set_variant_identifiers",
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