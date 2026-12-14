"""Emit the project's ``log10_rescaled_score`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class Log10RescaledScoreEmitter:
    """Rescale a p-value-like quantity onto [floor, 1.0] in log10 space.

    A null or NaN quantity stays null; a non-positive quantity saturates to
    the strongest score, 1.0; otherwise the quantity is linearly interpolated
    in log10 space between the weak reference point (which maps to the floor)
    and the strong reference point (which maps to 1.0), and the result is
    clamped to [floor, 1.0] for quantities past either reference point.
    """

    operator = "log10_rescaled_score"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 4:
            raise ValueError("log10_rescaled_score requires four arguments")
        value, out_min, weak_ref, strong_ref = (
            operand.sql() for operand in operands
        )

        def log10(node):
            return exp.Anonymous(this="log10", expressions=[node.copy()])

        def paren(node):
            return exp.Paren(this=node)

        numerator = exp.Mul(
            this=paren(
                exp.Sub(
                    this=exp.Literal.number(1.0),
                    expression=out_min.copy(),
                ),
            ),
            expression=paren(
                exp.Sub(
                    this=log10(value),
                    expression=log10(weak_ref),
                ),
            ),
        )
        denominator = paren(
            exp.Sub(
                this=log10(strong_ref),
                expression=log10(weak_ref),
            ),
        )
        rescaled = exp.Add(
            this=exp.Div(this=numerator, expression=denominator),
            expression=out_min.copy(),
        )
        clamped = exp.Least(
            this=exp.Literal.number(1.0),
            expressions=[
                exp.Greatest(this=out_min.copy(), expressions=[rescaled]),
            ],
        )
        return exp.Case(
            ifs=[
                exp.If(
                    this=exp.Or(
                        this=exp.Is(
                            this=value.copy(), expression=exp.Null(),
                        ),
                        expression=exp.Anonymous(
                            this="isnan", expressions=[value.copy()],
                        ),
                    ),
                    true=exp.Null(),
                ),
                exp.If(
                    this=exp.LTE(
                        this=value.copy(),
                        expression=exp.Literal.number(0),
                    ),
                    true=exp.Literal.number(1.0),
                ),
            ],
            default=clamped,
        )


__all__ = ["Log10RescaledScoreEmitter"]
