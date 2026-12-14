"""The baseline-expression family fragment.

The six aggregated intermediates are decoded by the shipped Parquet
reader; the family's one row operation restates each intermediate's rows
in the common shape the union stacks, with the declared absences a
source's scope leaves. The manifest routes the operation through the
RowOperationRouter by name.
"""

from collections.abc import Mapping

from project.modules.project_to_common_shape import (
    ProjectToCommonShapeEmitter,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "project_to_common_shape": ProjectToCommonShapeEmitter(),
}

PLANNERS: tuple = ()

EXECUTORS: tuple = ()