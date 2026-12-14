"""Emit the project's ``confidence_score`` operation as DuckDB SQL.

The score policy is the release's own mapping of the Gene2Phenotype
curation's confidence categories onto bounded ranking scores: definitive,
"both RD and IF" and strong categories map to 1.0, moderate to 0.5 and
limited to 0.01. A category the map does not state — the curation's
disputed and refuted categories among them — maps to null: an unscored
entry is not a zero and is not support. The map is consortium policy; the
relation that publishes this operation's result states it, and the
operation itself carries no categories of its own.
"""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)

#: The release's confidence-category score map, in the curation's vocabulary.
CONFIDENCE_SCORES: tuple[tuple[str, float], ...] = (
    ("definitive", 1.0),
    ("both RD and IF", 1.0),
    ("strong", 1.0),
    ("moderate", 0.5),
    ("limited", 0.01),
)


class ConfidenceScoreEmitter:
    """Map a stated confidence category onto its declared score."""

    operator = "confidence_score"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("confidence_score requires one argument")
        category = operands[0].sql()
        scored = exp.Case(
            this=category,
            ifs=[
                exp.If(
                    this=exp.Literal.string(score_category),
                    true=exp.Literal.number(score),
                )
                for score_category, score in CONFIDENCE_SCORES
            ],
            default=exp.Null(),
        )
        return exp.Cast(this=scored, to=exp.DataType.build("DOUBLE"))


__all__ = ["CONFIDENCE_SCORES", "ConfidenceScoreEmitter"]
