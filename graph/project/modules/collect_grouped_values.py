"""Collect stated values into one deduplicated list per group.

The operation reads (term, value) pairs — one row per statement a source
makes about a term — and states one row per term: the deduplicated list of
the values stated for it. A term no row states is absent, not empty; a term
whose values are all the same is stated once.

The operation carries no scope and no ordering policy: which pairs reach it
are declared in the row sources that feed it.
"""

from collections.abc import Sequence

from ekatlas import (
    Array,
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


class GroupedValues(Shape):
    term: Selection[str]
    values: Selection[Array[str]]


COLLECT_GROUPED_VALUES = RelationOperationSpec(
    name="collect_grouped_values",
    output=GroupedValues,
    grain="one_per_group",
)

collect_grouped_values = RelationOperation(COLLECT_GROUPED_VALUES)


class CollectGroupedValuesEmitter:
    """Emit the deduplicated value list per term."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT term, list(DISTINCT value) AS values
FROM {relation}
GROUP BY term
"""


__all__ = [
    "COLLECT_GROUPED_VALUES",
    "CollectGroupedValuesEmitter",
    "GroupedValues",
    "collect_grouped_values",
]