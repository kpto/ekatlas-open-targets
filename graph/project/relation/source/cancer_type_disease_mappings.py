"""The curated cancer-type-to-disease mappings the pinned file states.

The slice reads the acronym and the disease identifier only; the resolution
relation that maps the acronyms carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.cancer_type_disease_mapping import CancerTypeDiseaseMapping


class CancerTypeDiseaseMappings(
    SourceRelation[CancerTypeDiseaseMapping],
):
    options = SourceRelationOptions(
        name="cancer_type_disease_mappings",
        contract=Omitted,
    )

    cancer_type_acronym: Field[str] = field(
        name="Cancer_type_acronym",
        definition=FieldDefinition(
            value=(
                "The cancer type acronym the mapping file states for the "
                "row."
            ),
            null_meaning=(
                "The mapping file states no cancer type acronym for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    efo_id: Field[str] = field(
        name="EFO_id",
        definition=FieldDefinition(
            value=(
                "The disease identifier the mapping states for the cancer "
                "type — a CURIE of the disease namespace, which the column "
                "name does not restrict to the EFO prefix."
            ),
            null_meaning=(
                "The mapping file states no disease identifier for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
