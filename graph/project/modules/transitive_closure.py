"""Close a parent relation over itself into its ancestor pairs.

The operation reads parent pairs — one row per (term, parent) statement —
and states every (term, ancestor) pair the pairs imply, following the parent
links transitively until no new pair emerges. Cycles are absorbed by the
deduplicating union: a term that is its own ancestor states itself once, and
a cycle states each of its members once per reachable ancestor.

The operation is the graph's own; it carries no scope, no predicate policy
and no identity rewriting — those are declared in the row sources that feed
it.
"""

from collections.abc import Sequence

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


class ClosurePairs(Shape):
    term: Selection[str]
    ancestor: Selection[str]


TRANSITIVE_CLOSURE = RelationOperationSpec(
    name="transitive_closure",
    output=ClosurePairs,
    grain="one_per_group",
)

transitive_closure = RelationOperation(TRANSITIVE_CLOSURE)


class TransitiveClosureEmitter:
    """Emit the ancestor pairs a parent relation implies."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH RECURSIVE closure AS (
    SELECT term, parent AS ancestor
    FROM {relation}
    UNION
    SELECT closure.term, edges.parent
    FROM closure
    JOIN {relation} AS edges ON closure.ancestor = edges.term
)
SELECT DISTINCT term, ancestor
FROM closure
"""


__all__ = [
    "TRANSITIVE_CLOSURE",
    "ClosurePairs",
    "TransitiveClosureEmitter",
    "transitive_closure",
]