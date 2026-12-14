"""Aggregate scored evidence into one score per target-disease-datasource triple.

The operation reads scored evidence rows — one row per evidence statement
that names a target identity, a disease identity, its datasource and its
score — and states, for every triple with at least one such row, the
datasource's own score for the pair, plus the count of rows the score was
built from.

The aggregation is the release's own per-datasource construction, with its
policy constants: the triple's scores are sorted descending and the pool is
truncated to the top 50 (the cap is a maximum: the pool is truncated from
above, and a capped triple carries no marker). Each kept score is weighted
by the inverse square of its rank and the terms summed; the sum is divided
by ``MAX_HARMONIC_SUM``, the harmonic sum of 1/i^2 over i = 1..1000
(1.6439345666815597). The normaliser assumes a thousand contributors while
the cap is fifty, so a perfect triple reaches only about 0.989 and the
score never reaches 1.0.

Unlike the integrated score, no datasource weight is applied: the release's
per-datasource view states the datasource's own score, and both declared
sources carry the release maximum weight of 1.0 anyway. The release carries
a cumulative yearly window over these scores; this operation's input carries
no years, so the window collapses to the single pool.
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

from project.modules.aggregate_pair_score import MAX_HARMONIC_SUM, MAX_SCORES


class DatasourcePairScoreAggregate(Shape):
    target_id: Selection[str]
    disease_id: Selection[str]
    datasource_id: Selection[str]
    score: Selection[float]
    evidence_count: Selection[int]


AGGREGATE_DATASOURCE_PAIR_SCORE = RelationOperationSpec(
    name="aggregate_datasource_pair_score",
    output=DatasourcePairScoreAggregate,
    grain="one_per_group",
)

aggregate_datasource_pair_score = RelationOperation(
    AGGREGATE_DATASOURCE_PAIR_SCORE,
)


class AggregateDatasourcePairScoreEmitter:
    """Emit the per-datasource score over scored evidence rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH scored AS (
    SELECT target_id, disease_id, datasource_id, score
    FROM {relation}
),
ranked AS (
    SELECT target_id, disease_id, datasource_id, score,
           row_number() OVER w_triple AS rk
    FROM scored
    WINDOW w_triple AS (
        PARTITION BY target_id, disease_id, datasource_id
        ORDER BY score DESC
    )
),
counts AS (
    SELECT target_id, disease_id, datasource_id, count(*) AS evidence_count
    FROM scored
    GROUP BY target_id, disease_id, datasource_id
)
SELECT r.target_id, r.disease_id, r.datasource_id,
       sum(r.score / (r.rk * r.rk)) / {MAX_HARMONIC_SUM!r} AS score,
       c.evidence_count
FROM ranked r
JOIN counts c
  ON r.target_id = c.target_id AND r.disease_id = c.disease_id
 AND r.datasource_id = c.datasource_id
WHERE r.rk <= {MAX_SCORES}
GROUP BY r.target_id, r.disease_id, r.datasource_id, c.evidence_count
"""


__all__ = [
    "AGGREGATE_DATASOURCE_PAIR_SCORE",
    "AggregateDatasourcePairScoreEmitter",
    "DatasourcePairScoreAggregate",
    "aggregate_datasource_pair_score",
]
