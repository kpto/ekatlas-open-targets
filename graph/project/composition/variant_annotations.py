"""The variant-annotations family's composition fragment.

Owned by the variant-annotations author: its adapters' planners/executors
(the AlphaMissense TSV decoder) and the row operation that selects one
AlphaMissense prediction per variant (routed by operation name) compose
here. The manifest aggregates this fragment; nobody else edits it.
"""

from collections.abc import Mapping

from project.modules.alphamissense_tsv import (
    AlphaMissenseTsvExecutor,
    AlphaMissenseTsvPlanner,
)
from project.modules.select_alpha_missense_prediction import (
    SelectAlphaMissensePredictionEmitter,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "select_alpha_missense_prediction": SelectAlphaMissensePredictionEmitter(),
}

PLANNERS: tuple = (AlphaMissenseTsvPlanner(),)

EXECUTORS: tuple = (AlphaMissenseTsvExecutor(),)
