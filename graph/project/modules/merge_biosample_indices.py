"""Merge per-graph biosample index rows into one row per identifier.

The operation reads the rows the three biosample graphs state — one row per
(term, source) with the term's stripped identifier, its name, description,
the cross-reference and synonym structs the node's meta states, and the
source's merge rank (Uberon first, EFO second, Cell Ontology last) — and
states one row per distinct identifier:

* scalar fields take the first present value in merge-rank order, so Uberon
  wins a name or description shared with the Cell Ontology;
* list fields are the deduplicated union of every source's stated values,
  the item values read from the structs the graphs state, and normalised to
  the empty list where no source states values.

The operation states no filtering: a node the graph states is merged, and
the scope decisions (which EFO terms are candidates, which nodes are dropped)
are declared in the row sources that feed it.
"""

from collections.abc import Sequence

from ekatlas import (
    Array,
    Nullable,
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
    Struct,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class MergedBiosampleIndex(Shape):
    id: Selection[str]
    name: Selection[Nullable[str]]
    description: Selection[Nullable[str]]
    xrefs: Selection[Array[str]]
    synonyms: Selection[Array[str]]


MERGE_BIOSAMPLE_INDICES = RelationOperationSpec(
    name="merge_biosample_indices",
    output=MergedBiosampleIndex,
    grain="one_per_group",
)

merge_biosample_indices = RelationOperation(MERGE_BIOSAMPLE_INDICES)


class MergeBiosampleIndicesEmitter:
    """Emit the merged index over the ranked per-graph rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH merged AS (
    SELECT
        id,
        arg_min(name, source_rank)
            FILTER (WHERE name IS NOT NULL) AS name,
        arg_min(description, source_rank)
            FILTER (WHERE description IS NOT NULL) AS description
    FROM {relation}
    GROUP BY id
),
cross_references AS (
    SELECT id, list(DISTINCT x.val) AS xrefs
    FROM {relation}, unnest(xrefs) AS t(x)
    WHERE xrefs IS NOT NULL AND x.val IS NOT NULL
    GROUP BY id
),
synonyms AS (
    SELECT id, list(DISTINCT s.val) AS synonyms
    FROM {relation}, unnest(synonyms) AS t(s)
    WHERE synonyms IS NOT NULL AND s.val IS NOT NULL
    GROUP BY id
)
SELECT
    m.id,
    m.name,
    m.description,
    COALESCE(x.xrefs, []::VARCHAR[]) AS xrefs,
    COALESCE(s.synonyms, []::VARCHAR[]) AS synonyms
FROM merged m
LEFT JOIN cross_references x ON m.id = x.id
LEFT JOIN synonyms s ON m.id = s.id
"""


__all__ = [
    "MERGE_BIOSAMPLE_INDICES",
    "MergeBiosampleIndicesEmitter",
    "MergedBiosampleIndex",
    "merge_biosample_indices",
]