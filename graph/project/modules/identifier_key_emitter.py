"""Emit the project's ``identifier_key`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class IdentifierKeyEmitter:
    """The lookup key a source-side identifier is queried by.

    The lookup tables' keys are normalised on the identifier track: every
    character that is not a letter, a digit or an underscore is removed and
    the rest is lowercased. The operation states that normalisation, so a
    source-side identifier joins a lookup key only where both were normalised
    the same way.
    """

    operator = "identifier_key"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("identifier_key requires one argument")
        return exp.Lower(
            this=exp.RegexpReplace(
                this=operands[0].sql(),
                expression=exp.Literal.string("[^A-Za-z0-9_]"),
                replacement=exp.Literal.string(""),
            ),
        )


__all__ = ["IdentifierKeyEmitter"]
