"""Restate one source's rows in the common shape the union stacks.

The six aggregated intermediates share no single schema, and the union
stacks them only because each intermediate's rows are restated in the
common column set first. The operation reads one intermediate's rows and
states them in that set: every column the source states passes through
under its common name, and every column the source does not state becomes
a declared absence — a typed null. The grain is unchanged: one output row
per input row. Which column each source states is named by the operation's
parameter at the call that composes it, never restated here.
"""

import re
from collections.abc import Mapping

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
from ekatlas.distribution.service.internal.emission import (
    CANONICAL_SQL_TYPES,
)
from ekatlas.kernel.model.internal.json import thaw_json
from ekatlas.kernel.model.public.types import (
    LogicalType,
    NullableType,
    UnitType,
)


class CommonExpressionShape(Shape):
    target_from_source_id: Selection[Nullable[str]]
    target_id: Selection[Nullable[str]]
    datasource_id: Selection[Nullable[str]]
    datatype_id: Selection[Nullable[str]]
    unit: Selection[Nullable[str]]
    tissue_biosample_id: Selection[Nullable[str]]
    tissue_biosample_from_source: Selection[Nullable[str]]
    celltype_biosample_id: Selection[Nullable[str]]
    celltype_biosample_from_source: Selection[Nullable[str]]
    min: Selection[Nullable[float]]
    q1: Selection[Nullable[float]]
    median: Selection[Nullable[float]]
    q3: Selection[Nullable[float]]
    max: Selection[Nullable[float]]
    distribution_score: Selection[Nullable[float]]
    specificity_score: Selection[Nullable[float]]


PROJECT_TO_COMMON_SHAPE = RelationOperationSpec(
    name="project_to_common_shape",
    output=CommonExpressionShape,
    grain="one_per_input_row",
)

project_to_common_shape = RelationOperation(PROJECT_TO_COMMON_SHAPE)

_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def _sql_name(value: str) -> str:
    if not _IDENTIFIER.fullmatch(value):
        raise ValueError(
            f"the project_to_common_shape operation states column names "
            f"as plain SQL identifiers; {value!r} is not one"
        )
    return f'"{value}"'


def _absence_sql_type(logical: LogicalType) -> str:
    base = logical.value if isinstance(logical, NullableType) else logical
    if isinstance(base, UnitType):
        return CANONICAL_SQL_TYPES[base.name]
    raise ValueError(
        "the project_to_common_shape operation declares an absent column "
        f"as a typed null of a canonical scalar type; {base!r} is not one"
    )


def _stated_columns(plan: RowOperationDTO) -> Mapping[str, str | None]:
    values = {
        parameter.name: parameter.value
        for parameter in plan.parameters
    }
    columns = thaw_json(values.get("columns"))
    if not isinstance(columns, Mapping):
        raise ValueError(
            "the project_to_common_shape operation requires a 'columns' "
            "parameter mapping each common column to the input column "
            "that states it, or to a null absence"
        )
    names = {member.name for member in plan.output}
    if set(columns) != names:
        raise ValueError(
            f"the project_to_common_shape operation's 'columns' parameter "
            f"must state every common column; it misses "
            f"{sorted(names - set(columns))} and states "
            f"{sorted(set(columns) - names)} the shape does not have"
        )
    for name, column in columns.items():
        if column is not None and (
            not isinstance(column, str) or not column
        ):
            raise ValueError(
                f"the project_to_common_shape operation's 'columns' "
                f"parameter states {name!r} as {column!r}; an input "
                f"column must be a non-empty name or a null absence"
            )
    return dict(columns)


class ProjectToCommonShapeEmitter:
    """Emit the restatement of one source's rows in the common shape."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        stated = _stated_columns(plan)
        available = {
            member.name for member in context.shape_for(plan.input)
        }
        items = []
        for member in plan.output:
            column = stated[member.name]
            if column is None:
                items.append(
                    f"CAST(NULL AS "
                    f"{_absence_sql_type(member.logical_type)}) "
                    f"AS {_sql_name(member.name)}"
                )
                continue
            if column not in available:
                raise ValueError(
                    f"the project_to_common_shape operation states the "
                    f"column {column!r} for {member.name!r}, which the "
                    f"input relation does not expose"
                )
            items.append(
                f"{_sql_name(column)} AS {_sql_name(member.name)}"
            )
        return f"SELECT {', '.join(items)}\nFROM {relation}\n"


__all__ = [
    "PROJECT_TO_COMMON_SHAPE",
    "CommonExpressionShape",
    "ProjectToCommonShapeEmitter",
    "project_to_common_shape",
]