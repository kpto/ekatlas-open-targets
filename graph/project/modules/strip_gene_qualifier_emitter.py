"""Emit the project's ``strip_gene_qualifier`` operation as DuckDB SQL.

The qualifier the operation removes is the gene-specific prefix a curator
prefixes to a disease label: a run of characters that are not line breaks,
followed by ``-related ``. Every occurrence is removed, as the curation's own
label rewriting removes it; a label carrying no qualifier passes through
unchanged.
"""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)

#: The qualifier pattern: a non-line-break run before ``-related ``.
GENE_QUALIFIER_PATTERN = "[^\\n\\r\\x{0085}\\x{2028}\\x{2029}]+-related "


class StripGeneQualifierEmitter:
    """Remove the gene-specific qualifier from a curated disease label."""

    operator = "strip_gene_qualifier"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("strip_gene_qualifier requires one argument")
        return exp.RegexpReplace(
            this=operands[0].sql(),
            expression=exp.Literal.string(GENE_QUALIFIER_PATTERN),
            replacement=exp.Literal.string(""),
        )


__all__ = ["GENE_QUALIFIER_PATTERN", "StripGeneQualifierEmitter"]
