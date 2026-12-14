"""Supersede live terms whose labels collide, by the curated ontology priority.

Terms sharing a lowercased label are one term; the survivor is the term from
the higher-priority ontology — mondo before efo before oba before orphanet
before hp, every other ontology last — ties broken by CURIE order. The
reference implementation leaves equal-rank ties to its sort's stability; this
operation states the tie-break so the resolution is reproducible.

The operation annotates every input row: ``superseded`` says whether the term
loses its label to another term, and ``superseded_by`` names the survivor's
CURIE when it does. It filters nothing; the relations that read it declare
what survives. The priority table is consortium policy stated in the relation
that publishes this operation's result, not a property of the source.
"""

from collections.abc import Sequence

from ekatlas import (
    Nullable,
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


class LabelResolution(Shape):
    term: Selection[str]
    url: Selection[str]
    label: Selection[str]
    superseded: Selection[bool]
    superseded_by: Selection[Nullable[str]]


SUPERSEDE_LABEL_COLLISIONS = RelationOperationSpec(
    name="supersede_label_collisions",
    output=LabelResolution,
    grain="one_per_input_row",
)

supersede_label_collisions = RelationOperation(SUPERSEDE_LABEL_COLLISIONS)

#: The consortium's ontology priority for label collisions: lower wins.
_ONTOLOGY_PRIORITY_SQL = (
    "CASE lower(split_part(term, '_', 1)) "
    "WHEN 'mondo' THEN 1 "
    "WHEN 'efo' THEN 2 "
    "WHEN 'oba' THEN 3 "
    "WHEN 'orphanet' THEN 4 "
    "WHEN 'hp' THEN 100 "
    "ELSE 99 END"
)


class SupersedeLabelCollisionsEmitter:
    """Emit the per-term label-collision annotation over the input rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH keyed AS (
    SELECT term, url, label,
           lower(label) AS label_key,
           {_ONTOLOGY_PRIORITY_SQL} AS ontology_priority
    FROM {relation}
),
ranked AS (
    SELECT keyed.*,
           count(*) OVER w AS group_size,
           first_value(term) OVER (
               PARTITION BY label_key
               ORDER BY ontology_priority, term
               ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
           ) AS survivor_term
    FROM keyed
    WINDOW w AS (PARTITION BY label_key)
)
SELECT term, url, label,
       (group_size > 1 AND term <> survivor_term) AS superseded,
       CASE WHEN group_size > 1 AND term <> survivor_term
            THEN survivor_term ELSE NULL END AS superseded_by
FROM ranked
"""


__all__ = [
    "LabelResolution",
    "SUPERSEDE_LABEL_COLLISIONS",
    "SupersedeLabelCollisionsEmitter",
    "supersede_label_collisions",
]