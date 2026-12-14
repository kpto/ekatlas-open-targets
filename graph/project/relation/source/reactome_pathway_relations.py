"""The parent-child pathway relations the pinned Reactome relation file states.

The file carries no header row: its columns are positional. Each row states a
parent pathway identifier and the child pathway identifier beneath it — the
file's own structure places a top-level pathway only in the first column, so
the first column is the parent and the second the child. The file states no
row identifier and no contract; the relation that scopes and keys these rows
carries it.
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


class ReactomePathwayRelations(SourceRelation[Reactome]):
    options = SourceRelationOptions(
        name="reactome_pathway_relations",
        contract=Omitted,
    )

    parent_pathway_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The identifier of the parent pathway the file states for the "
                "relation — the first column, in Reactome's own "
                "'R-<species>-<n>' form."
            ),
            null_meaning=(
                "The file states no parent pathway identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    child_pathway_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The identifier of the child pathway the file states for the "
                "relation — the second column."
            ),
            null_meaning=(
                "The file states no child pathway identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
