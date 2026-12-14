"""Select one AlphaMissense prediction per variant coordinate composition.

The operation reads the predictions the two pinned files state for the
variants the index names — one row per (variant, transcript, file) — and
states, for every variant with at least one prediction, the single
prediction the selection policy names:

* Where both files state one (variant, transcript), the canonical file's
  row stands (the release's partition keeps the first; the canonical file
  is concatenated first).
* Of the surviving predictions, the maximum pathogenicity score is
  selected — the adverse side is a maximum — a null score never wins.
* Equal scores are broken by the file precedence first (canonical before
  isoform) and then by the transcript identifier in text order; the
  release breaks them by VEP transcript consequence rank, which the input
  carries no version of.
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


class AlphaMissensePrediction(Shape):
    variant_id: Selection[str]
    transcript_id: Selection[str]
    am_pathogenicity: Selection[float]
    am_class: Selection[str]


SELECT_ALPHA_MISSENSE_PREDICTION = RelationOperationSpec(
    name="select_alpha_missense_prediction",
    output=AlphaMissensePrediction,
    grain="one_per_group",
)

select_alpha_missense_prediction = RelationOperation(
    SELECT_ALPHA_MISSENSE_PREDICTION,
)


class SelectAlphaMissensePredictionEmitter:
    """Emit the selected prediction of each variant's file predictions."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH keyed AS (
    SELECT variant_id, transcript_id, am_pathogenicity, am_class,
           source_rank,
           row_number() OVER w_per_key AS key_rk
    FROM {relation}
    WINDOW w_per_key AS (
        PARTITION BY variant_id, transcript_id
        ORDER BY source_rank ASC
    )
),
ranked AS (
    SELECT variant_id, transcript_id, am_pathogenicity, am_class,
           row_number() OVER w_best AS best_rk
    FROM keyed
    WHERE key_rk = 1
    WINDOW w_best AS (
        PARTITION BY variant_id
        ORDER BY am_pathogenicity DESC NULLS LAST,
                 source_rank ASC,
                 transcript_id ASC
    )
)
SELECT variant_id, transcript_id, am_pathogenicity, am_class
FROM ranked
WHERE best_rk = 1
"""


__all__ = [
    "SELECT_ALPHA_MISSENSE_PREDICTION",
    "AlphaMissensePrediction",
    "SelectAlphaMissensePredictionEmitter",
    "select_alpha_missense_prediction",
]
