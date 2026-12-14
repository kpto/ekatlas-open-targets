"""The project's log10 rescale operation: a bounded ranking score from a
p-value-like quantity, in log10 space between two reference points."""

from collections.abc import Mapping

from ekatlas import FLOAT, Selection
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


def _nullable_float_result(
    types: tuple[LogicalType, ...], parameters: Mapping[str, object],
) -> LogicalType:
    return (
        NullableType(FLOAT)
        if any(isinstance(item, NullableType) for item in types)
        else FLOAT
    )


LOG10_RESCALED_SCORE = OperationSpec(
    name="log10_rescaled_score",
    arity=4,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_float,
            description=(
                "the p-value-like quantity to rescale; null or NaN stays "
                "null, a non-positive value saturates to 1.0"
            ),
        ),
        ArgumentSpec(
            accepts=_accepts_float,
            description=(
                "the score the weak reference point maps to; it is also "
                "the clamp floor"
            ),
        ),
        ArgumentSpec(
            accepts=_accepts_float,
            description="the weak reference value, which maps to the floor",
        ),
        ArgumentSpec(
            accepts=_accepts_float,
            description="the strong reference value, which maps to 1.0",
        ),
    ),
    result_type=_nullable_float_result,
)

log10_rescaled_score: Operation[
    [
        Selection[float | None],
        Selection[float],
        Selection[float],
        Selection[float],
    ],
    float | None,
] = Operation(LOG10_RESCALED_SCORE)

__all__ = ["LOG10_RESCALED_SCORE", "log10_rescaled_score"]
