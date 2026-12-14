"""Emit the project's ``within_closed_bounds`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class WithinClosedBoundsEmitter:
    """Place a stated score in a closed interval.

    A null score stays null; otherwise the score is within the bounds when
    it is at or above the low end and at or below the high end — both ends
    inclusive.
    """

    operator = "within_closed_bounds"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 3:
            raise ValueError("within_closed_bounds requires three arguments")
        score, low, high = (operand.sql() for operand in operands)
        return exp.Case(
            ifs=[
                exp.If(
                    this=exp.Is(
                        this=exp.cast(score, "DOUBLE"),
                        expression=exp.Null(),
                    ),
                    true=exp.Null(),
                ),
            ],
            default=exp.And(
                this=exp.GTE(
                    this=exp.cast(score, "DOUBLE"),
                    expression=exp.cast(low, "DOUBLE"),
                ),
                expression=exp.LTE(
                    this=exp.cast(score, "DOUBLE"),
                    expression=exp.cast(high, "DOUBLE"),
                ),
            ),
        )


__all__ = ["WithinClosedBoundsEmitter"]