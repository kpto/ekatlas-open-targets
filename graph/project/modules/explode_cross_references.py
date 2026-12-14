"""Explode the cross-references the graph states on each node into pairs.

The operation reads the surviving disease-namespace nodes — one row per term
with its stated annotations — and states one row per (term URL,
cross-reference value) pair the nodes carry: the join keys the
disease-phenotype annotations resolve through. A node whose meta states no
cross-references contributes no pair; a null cross-reference value contributes
no pair.

The operation states no scope and no identity rewriting: which nodes reach
it, and what the pairs resolve against, are declared in the row sources that
feed it.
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


class CrossReferencePair(Shape):
    url: Selection[str]
    xref: Selection[str]


EXPLODE_CROSS_REFERENCES = RelationOperationSpec(
    name="explode_cross_references",
    output=CrossReferencePair,
    grain="one_per_group",
)

explode_cross_references = RelationOperation(EXPLODE_CROSS_REFERENCES)


class ExplodeCrossReferencesEmitter:
    """Emit the (term URL, cross-reference) pairs the nodes state."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT "left".url AS url, x.val AS xref
FROM {relation}, unnest("right".meta.xrefs) AS x
WHERE x.val IS NOT NULL
"""


__all__ = [
    "EXPLODE_CROSS_REFERENCES",
    "CrossReferencePair",
    "ExplodeCrossReferencesEmitter",
    "explode_cross_references",
]