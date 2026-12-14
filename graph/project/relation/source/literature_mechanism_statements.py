"""The literature mechanism statements the pinned extraction states.

The slice reads only the drug accession the extraction states, so the
relation states no contract; the mapped-accession relation that unions the
present mappings carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.literature_mechanism_of_action import (
    LiteratureMechanismOfAction,
)


class LiteratureMechanismStatements(SourceRelation[LiteratureMechanismOfAction]):
    options = SourceRelationOptions(
        name="literature_mechanism_statements",
        contract=Omitted,
    )

    molecule_id: Field[str] = field(
        name="drugId",
        definition=FieldDefinition(
            value=(
                "The ChEMBL accession the extraction states for the "
                "mechanism's drug."
            ),
            null_meaning=(
                "The extraction states no accession for this statement's "
                "drug."
            ),
        ),
        meaning=Omitted,
    )