"""Emit the project's ``lower_text`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class LowerTextEmitter:
    """State a stated text lowercased.

    The letters are lowercased and every other character is kept as stated;
    a null text stays null.
    """

    operator = "lower_text"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("lower_text requires one argument")
        return exp.Lower(this=operands[0].sql())


__all__ = ["LowerTextEmitter"]
