"""The project's lower-text operation: the name-case-folded text a
name-matching join queries by, for sources that state names in mixed case."""

from collections.abc import Mapping

from ekatlas import STR, Selection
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


def _nullable_str_result(
    types: tuple[LogicalType, ...], parameters: Mapping[str, object],
) -> LogicalType:
    del parameters
    return (
        NullableType(STR)
        if any(isinstance(item, NullableType) for item in types)
        else STR
    )


LOWER_TEXT = OperationSpec(
    name="lower_text",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_str,
            description=(
                "the stated text; its letters lowercased and every other "
                "character kept as stated, a null text staying null"
            ),
        ),
    ),
    result_type=_nullable_str_result,
)

lower_text: Operation[
    [Selection[str | None]],
    str | None,
] = Operation(LOWER_TEXT)

__all__ = ["LOWER_TEXT", "lower_text"]
