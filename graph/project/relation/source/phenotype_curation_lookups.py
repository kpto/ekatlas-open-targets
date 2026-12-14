"""The curated phenotype readings the pinned lookup states.

The lookup states no row identity of its own — an annotation text may appear
more than once, with different curated reading lists — so this relation
states no contract; the curated-annotation relation that joins it carries
the contract.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.phenotype_curation_lookup import PhenotypeCurationLookup


class PhenotypeCurationLookups(SourceRelation[PhenotypeCurationLookup]):
    options = SourceRelationOptions(
        name="phenotype_curation_lookups",
        contract=Omitted,
    )

    genotypeAnnotationText: Field[str] = field(
        name="genotypeAnnotationText",
        definition=FieldDefinition(
            value=(
                "The annotation text the curated reading belongs to, as "
                "the lookup states it."
            ),
            null_meaning="The lookup states no annotation text.",
        ),
        meaning=Omitted,
    )
    phenotypeText: Field[Array[str]] = field(
        name="phenotypeText",
        definition=FieldDefinition(
            value=(
                "The phenotype readings the curators state for the "
                "annotation text."
            ),
            null_meaning="The lookup states no curated reading list.",
        ),
        meaning=Omitted,
    )
