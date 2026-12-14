"""Aggregate scored evidence into one score per target-disease pair.

The operation reads scored evidence rows — one row per evidence statement
that names a target identity, a disease identity, its datasource and its
score — and states, for every pair with at least one such row, the pair's
integrated score across the datasources, plus the count of rows the pair's
score was built from.

The aggregation is the release's own, with its policy constants:

*   Per datasource, the pair's scores are sorted descending and the pool is
    truncated to the top 50 (the cap is a maximum: the pool is truncated
    from above, and a capped pair carries no marker). Each kept score is
    weighted by the inverse square of its rank and the terms summed; the sum
    is divided by ``MAX_HARMONIC_SUM``, the harmonic sum of 1/i^2 over
    i = 1..1000 (1.6439345666815597). The normaliser assumes a thousand
    contributors while the cap is fifty, so a perfect pair reaches only
    about 0.989 and the score never reaches 1.0.
*   Each datasource score is multiplied by the datasource weight. The pinned
    weights are 1.0 for intogen and 1.0 for gene2phenotype — the release's
    maximum weight for both; a higher weight means a stronger datasource. A
    datasource without a stated weight contributes nothing (the release
    inner-joins to its weight table and drops the rest silently).
*   Per pair, the weighted datasource scores are sorted descending, capped
    at the top 50 again, rank-squared weighted, summed and divided by
    ``MAX_HARMONIC_SUM``.

The release carries a cumulative yearly window and a per-year cum-max over
those; this operation's input carries no years, so the window collapses to
the single pool and the cum-max is the identity.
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


class PairScoreAggregate(Shape):
    target_id: Selection[str]
    disease_id: Selection[str]
    score: Selection[float]
    evidence_count: Selection[int]


#: The normalising harmonic sum: sum of 1/i^2 over i = 1..1000.
MAX_HARMONIC_SUM = 1.6439345666815597

#: The per-pool truncation cap: the top-N scores, N = 50.
MAX_SCORES = 50

#: The datasource weights the release states for the two declared sources.
#: Higher weight = stronger datasource; both sit at the release maximum.
WEIGHTS_SQL = (
    "CASE datasource_id "
    "WHEN 'intogen' THEN 1.0 "
    "WHEN 'gene2phenotype' THEN 1.0 "
    "END"
)

AGGREGATE_PAIR_SCORE = RelationOperationSpec(
    name="aggregate_pair_score",
    output=PairScoreAggregate,
    grain="one_per_group",
)

aggregate_pair_score = RelationOperation(AGGREGATE_PAIR_SCORE)


class AggregatePairScoreEmitter:
    """Emit the per-pair integrated score over scored evidence rows."""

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
           row_number() OVER w_datasource AS rk
    FROM scored
    WINDOW w_datasource AS (
        PARTITION BY target_id, disease_id, datasource_id
        ORDER BY score DESC
    )
),
datasource_scores AS (
    SELECT target_id, disease_id, datasource_id,
           sum(score / (rk * rk)) / {MAX_HARMONIC_SUM!r} AS ds_score
    FROM ranked
    WHERE rk <= {MAX_SCORES}
    GROUP BY target_id, disease_id, datasource_id
),
weighted AS (
    SELECT target_id, disease_id,
           ds_score * ({WEIGHTS_SQL}) AS weighted_score
    FROM datasource_scores
),
outer_ranked AS (
    SELECT target_id, disease_id, weighted_score,
           row_number() OVER w_pair AS rk
    FROM weighted
    WHERE weighted_score IS NOT NULL
    WINDOW w_pair AS (
        PARTITION BY target_id, disease_id
        ORDER BY weighted_score DESC
    )
),
counts AS (
    SELECT target_id, disease_id, count(*) AS evidence_count
    FROM scored
    GROUP BY target_id, disease_id
)
SELECT o.target_id, o.disease_id,
       sum(o.weighted_score / (o.rk * o.rk)) / {MAX_HARMONIC_SUM!r} AS score,
       c.evidence_count
FROM outer_ranked o
JOIN counts c
  ON o.target_id = c.target_id AND o.disease_id = c.disease_id
WHERE o.rk <= {MAX_SCORES}
GROUP BY o.target_id, o.disease_id, c.evidence_count
"""


__all__ = [
    "AGGREGATE_PAIR_SCORE",
    "AggregatePairScoreEmitter",
    "MAX_HARMONIC_SUM",
    "MAX_SCORES",
    "PairScoreAggregate",
    "aggregate_pair_score",
]
