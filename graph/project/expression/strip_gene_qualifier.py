"""The project's gene-qualifier strip: a curated disease label less the
gene-specific qualifier the curator prefixed to it."""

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


STRIP_GENE_QUALIFIER = OperationSpec(
    name="strip_gene_qualifier",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=_accepts_str,
            description=(
                "the curated disease label; every occurrence of a run of "
                "non-line-break characters followed by '-related ' is "
                "removed from it"
            ),
        ),
    ),
    result_type=_nullable_str_result,
)

strip_gene_qualifier: Operation[
    [Selection[str | None]],
    str | None,
] = Operation(STRIP_GENE_QUALIFIER)

__all__ = ["STRIP_GENE_QUALIFIER", "strip_gene_qualifier"]
