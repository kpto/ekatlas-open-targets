"""The project's curie operation: the identifier a node URL names."""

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
    return (
        NullableType(STR)
        if any(isinstance(item, NullableType) for item in types)
        else STR
    )


CURIE = OperationSpec(
    name="curie",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_str,
            description="the node URL whose CURIE is read",
        ),
    ),
    result_type=_nullable_str_result,
)

curie: Operation[[Selection[str]], str] = Operation(CURIE)

__all__ = ["CURIE", "curie"]