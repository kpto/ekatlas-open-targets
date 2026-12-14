"""State the identifiers the pinned export states about each term.

The operation reads the pinned HPO full export's node rows and states, for
every node, the two identifier lists the export carries about it:

* the alternative identifiers — the values of the property values whose
  predicate is the hasAlternativeId predicate, each value's last path
  segment with colons replaced by underscores, the spelling the release's
  phenotype join depends on; stated in the order the export states them,
  without deduplication;
* the cross-references — the deduplicated values of the node's stated
  cross-references, null values dropped.

A node whose basic property values state no hasAlternativeId gets the absent
list for alternative identifiers; a node whose meta states no
cross-references gets the absent list for cross-references. The operation
states what the source states under the properties' own names: an
alternative identifier is an identifier a term has also carried, and the
operation does not read it as an obsolete-term pointer.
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


class StatedIdentifiers(Shape):
    id: Selection[str]
    alternative_ids: Selection[Array[str]]
    db_xrefs: Selection[Array[str]]


STATED_IDENTIFIERS = RelationOperationSpec(
    name="stated_identifiers",
    output=StatedIdentifiers,
    grain="one_per_input_row",
)

stated_identifiers = RelationOperation(STATED_IDENTIFIERS)


class StatedIdentifiersEmitter:
    """Emit each node's alternative identifiers and cross-references."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH alternatives AS (
    SELECT id, list(
        regexp_replace(regexp_extract(bpv.val, '[^/]+$'), ':', '_', 'g')
    ) AS alternative_ids
    FROM {relation}, unnest(meta.basicPropertyValues) AS t(bpv)
    WHERE bpv.pred =
        'http://www.geneontology.org/formats/oboInOwl#hasAlternativeId'
    GROUP BY id
),
cross_references AS (
    SELECT id, list(DISTINCT x.val) AS db_xrefs
    FROM {relation}, unnest(meta.xrefs) AS t(x)
    WHERE x.val IS NOT NULL
    GROUP BY id
)
SELECT r.id, a.alternative_ids, x.db_xrefs
FROM {relation} r
LEFT JOIN alternatives a ON r.id = a.id
LEFT JOIN cross_references x ON r.id = x.id
"""


__all__ = [
    "STATED_IDENTIFIERS",
    "StatedIdentifiers",
    "StatedIdentifiersEmitter",
    "stated_identifiers",
]