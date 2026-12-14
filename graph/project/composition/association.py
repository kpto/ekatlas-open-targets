"""The association-scoring fragments.

The value operations that turn stated evidence into scored support (log10
rescaled q-values, confidence categories, identifier keys, gene-qualifier
stripping) and the pair-aggregation row operation (harmonic sum with the
declared cap, rank weighting and normaliser). The manifest routes the
aggregation through the RowOperationRouter by operation name.
"""

from collections.abc import Mapping

from project.expression.confidence_score import CONFIDENCE_SCORE
from project.expression.identifier_key import IDENTIFIER_KEY
from project.expression.log10_rescaled_score import LOG10_RESCALED_SCORE
from project.expression.strip_gene_qualifier import STRIP_GENE_QUALIFIER
from project.modules.aggregate_pair_score import AggregatePairScoreEmitter
from project.modules.confidence_score_emitter import ConfidenceScoreEmitter
from project.modules.identifier_key_emitter import IdentifierKeyEmitter
from project.modules.log10_rescaled_score_emitter import (
    Log10RescaledScoreEmitter,
)
from project.modules.strip_gene_qualifier_emitter import (
    StripGeneQualifierEmitter,
)

OPERATIONS = (
    LOG10_RESCALED_SCORE,
    CONFIDENCE_SCORE,
    IDENTIFIER_KEY,
    STRIP_GENE_QUALIFIER,
)

OPERATOR_EMITTERS = (
    Log10RescaledScoreEmitter(),
    ConfidenceScoreEmitter(),
    IdentifierKeyEmitter(),
    StripGeneQualifierEmitter(),
)

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "aggregate_pair_score": AggregatePairScoreEmitter(),
}

PLANNERS: tuple = ()

EXECUTORS: tuple = ()