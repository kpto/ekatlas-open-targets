"""Close a direct ancestor link set into full lineages.

The operation reads one direct link row per (term, ancestor) pair — a term
and a term it stands directly under — and states every link the input
implies: each link itself, and each pair connected by however many links.
A term the input links to itself closes to itself, so a reflexive input
closes reflexively; the closure's own de-duplication terminates cycles.

The operation closes what it is given; it selects no links, resolves no
identifiers and bounds no depth. The relation that publishes the result
states which links it closes and over which universe.
"""

from ekatlas import (
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class AncestorClosure(Shape):
    term: Selection[str]
    ancestor: Selection[str]


ANCESTOR_CLOSURE = RelationOperationSpec(
    name="ancestor_closure",
    output=AncestorClosure,
    grain="one_per_group",
)

ancestor_closure = RelationOperation(ANCESTOR_CLOSURE)


class AncestorClosureEmitter:
    """Emit the transitive closure of the direct ancestor links."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH RECURSIVE links AS (
    SELECT term, ancestor
    FROM {relation}
),
closed AS (
    SELECT term, ancestor
    FROM links
    UNION
    SELECT l.term, c.ancestor
    FROM links l
    JOIN closed c ON l.ancestor = c.term
)
SELECT term, ancestor
FROM closed
"""


__all__ = [
    "ANCESTOR_CLOSURE",
    "AncestorClosure",
    "AncestorClosureEmitter",
    "ancestor_closure",
]
