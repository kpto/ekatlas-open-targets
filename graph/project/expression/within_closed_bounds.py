"""The project's closed-bounds operation: whether a stated score lies in a
closed interval, the low end the inclusive minimum and the high end the
inclusive maximum."""

from collections.abc import Mapping

from ekatlas import BOOL, Selection
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)
from ekatlas.kernel.model.public.types import (
    LogicalType,
    NullableType,
    UnitType,
)


def _accepts_float(logical_type: LogicalType) -> bool:
    base = (
        logical_type.value
        if isinstance(logical_type, NullableType)
        else logical_type
    )
    return isinstance(base, UnitType) and base.name == "float"


def _nullable_bool_result(
    types: tuple[LogicalType, ...], parameters: Mapping[str, object],
) -> LogicalType:
    return (
        NullableType(BOOL)
        if any(isinstance(item, NullableType) for item in types)
        else BOOL
    )


WITHIN_CLOSED_BOUNDS = OperationSpec(
    name="within_closed_bounds",
    arity=3,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_float,
            description=(
                "the stated score to place; a null score stays null — it "
                "neither passes nor fails the bounds"
            ),
        ),
        ArgumentSpec(
            accepts=_accepts_float,
            description=(
                "the interval's low end, the inclusive minimum: a score "
                "equal to it is within the bounds"
            ),
        ),
        ArgumentSpec(
            accepts=_accepts_float,
            description=(
                "the interval's high end, the inclusive maximum: a score "
                "equal to it is within the bounds"
            ),
        ),
    ),
    result_type=_nullable_bool_result,
)

within_closed_bounds: Operation[
    [
        Selection[float | None],
        Selection[float],
        Selection[float],
    ],
    bool | None,
] = Operation(WITHIN_CLOSED_BOUNDS)

__all__ = ["WITHIN_CLOSED_BOUNDS", "within_closed_bounds"]