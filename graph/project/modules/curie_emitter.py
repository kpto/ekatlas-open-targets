"""Emit the project's ``curie`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class CurieEmitter:
    """Read the last path segment of a present URL."""

    operator = "curie"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("curie requires one argument")
        return exp.Anonymous(
            this="regexp_extract",
            expressions=[
                operands[0].sql(),
                exp.Literal.string("[^/]+$"),
            ],
        )


__all__ = ["CurieEmitter"]