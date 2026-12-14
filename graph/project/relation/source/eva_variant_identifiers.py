"""The variant identifiers the pinned EVA evidence file states.

The slice reads only the identifier: the file's evidence fields (clinical
significance, consequence, disease, target) are outside this slice, and the
file states no row identity, so the relation states no contract. The variant
index that unions the three present sources carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.eva import Eva


class EvaVariantIdentifiers(SourceRelation[Eva]):
    options = SourceRelationOptions(
        name="eva_variant_identifiers",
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