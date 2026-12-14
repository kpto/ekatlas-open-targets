"""The association-depth family's composition fragment.

The row operations this slice's relations pin: the per-datasource score
aggregation and the disease-ancestor closure, both routed through the
RowOperationRouter by operation name. The family's view target — the
deferred step that writes the per-datasource pair-score view for readers
to query, the association edge carrying the pair's integrated score —
composes here too. Novelty and timeseries compose nothing: the scored
evidence states no dates, so the release's yearly windows and novelty
decay have nothing to consume, and the slice declares them out of scope
in the relations it publishes. The manifest aggregates this fragment;
nobody else edits it.
"""

from collections.abc import Mapping

from project.modules.aggregate_datasource_pair_score import (
    AggregateDatasourcePairScoreEmitter,
)
from project.modules.ancestor_closure import AncestorClosureEmitter
from project.modules.datasource_view import (
    DatasourceViewExecutor,
    DatasourceViewPlanner,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "aggregate_datasource_pair_score": AggregateDatasourcePairScoreEmitter(),
    "ancestor_closure": AncestorClosureEmitter(),
}

PLANNERS: tuple = (DatasourceViewPlanner(),)

EXECUTORS: tuple = (DatasourceViewExecutor(),)
