"""The project's confidence-category score: the bounded ranking score a
stated evidence-confidence category maps to."""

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


def _accepts_str(logical_type: LogicalType) -> bool:
    base = (
        logical_type.value
        if isinstance(logical_type, NullableType)
        else logical_type
    )
    return isinstance(base, UnitType) and base.name == "str"


def _nullable_float_result(
    types: tuple[LogicalType, ...], parameters: Mapping[str, object],
) -> LogicalType:
    return (
        NullableType(FLOAT)
        if any(isinstance(item, NullableType) for item in types)
        else FLOAT
    )


CONFIDENCE_SCORE = OperationSpec(
    name="confidence_score",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_str,
            description=(
                "the stated evidence-confidence category; a category the "
                "declared map does not state maps to null"
            ),
        ),
    ),
    result_type=_nullable_float_result,
)

confidence_score: Operation[
    [Selection[str | None]],
    float | None,
] = Operation(CONFIDENCE_SCORE)

__all__ = ["CONFIDENCE_SCORE", "confidence_score"]
