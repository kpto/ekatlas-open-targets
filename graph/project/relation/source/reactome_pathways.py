"""The pathway statements the pinned Reactome pathway file states.

The file carries no header row: its columns are positional, and the decoder
assigns the declared names by column order. The file states no contract here;
the human-pathway relation that scopes and keys the statements carries it.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.reactome import Reactome


class ReactomePathways(SourceRelation[Reactome]):
    options = SourceRelationOptions(
        name="reactome_pathways",
        contract=Omitted,
    )

    pathway_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The pathway identifier the file states for the pathway, in "
                "Reactome's own 'R-<species>-<n>' form."
            ),
            null_meaning="The file states no pathway identifier for this row.",
        ),
        meaning=Omitted,
    )
    pathway_name: Field[str] = field(
        definition=FieldDefinition(
            value="The pathway name the file states for the pathway.",
            null_meaning="The file states no pathway name for this row.",
        ),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The species the file states for the pathway, as its own "
                "scientific name."
            ),
            null_meaning="The file states no species for this row.",
        ),
        meaning=Omitted,
    )
