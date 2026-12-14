"""Emit the project's ``score_as_number`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class ScoreAsNumberEmitter:
    """State a stated score as a real number.

    An integer score is cast to a double — the pinned files' integer
    scores are exact in the target type — and a null score stays null.
    """

    operator = "score_as_number"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("score_as_number requires one argument")
        return exp.Cast(
            this=operands[0].sql(),
            to=exp.DataType(this=exp.DataType.Type.DOUBLE),
        )


__all__ = ["ScoreAsNumberEmitter"]
