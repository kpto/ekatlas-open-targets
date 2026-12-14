"""The target-annotation family's composition fragment.

Owned by the target-annotation author: any adapters, operations, emitters or
routes its slices add compose here. The manifest aggregates this fragment;
nobody else edits it.
"""

from collections.abc import Mapping

from project.modules.depmap_effect_matrix import (
    DepMapEffectMatrixExecutor,
    DepMapEffectMatrixPlanner,
)
from project.modules.depmap_gene_effect_summary import (
    DepMapGeneEffectSummaryEmitter,
)
from project.modules.tractability_bucket_unpivot import (
    TractabilityBucketUnpivotEmitter,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "depmap_gene_effect_summary": DepMapGeneEffectSummaryEmitter(),
    "tractability_bucket_unpivot": TractabilityBucketUnpivotEmitter(),
}

PLANNERS: tuple = (DepMapEffectMatrixPlanner(),)

EXECUTORS: tuple = (DepMapEffectMatrixExecutor(),)
