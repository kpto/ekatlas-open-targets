"""The project's score-as-number operation: a stated score stated as a
real number, for the streams whose sources state their scores as
integers."""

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


def _accepts_numeric(logical_type: LogicalType) -> bool:
    base = (
        logical_type.value
        if isinstance(logical_type, NullableType)
        else logical_type
    )
    return (
        isinstance(base, UnitType) and base.name in {"int", "float"}
    )


def _always_nullable_float_result(
    types: tuple[LogicalType, ...], parameters: Mapping[str, object],
) -> LogicalType:
    del types, parameters
    return NullableType(FLOAT)


SCORE_AS_NUMBER = OperationSpec(
    name="score_as_number",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_numeric,
            description=(
                "the stated score; an integer score is stated exactly as "
                "a real number, and a null score stays null"
            ),
        ),
    ),
    result_type=_always_nullable_float_result,
)

score_as_number: Operation[
    [Selection[int | None]],
    float | None,
] = Operation(SCORE_AS_NUMBER)

__all__ = ["SCORE_AS_NUMBER", "score_as_number"]