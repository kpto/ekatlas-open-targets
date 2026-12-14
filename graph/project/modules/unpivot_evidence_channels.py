"""Unpivot stated evidence-channel scores into one row per channel.

The operation reads link rows — one row per pair with the channel scores a
source file states in columns — and states one row per channel whose score
is positive: the channel's stated name, the score and the pair's combined
score carried along. A channel the file states as zero states no evidence
and contributes no row; a row whose channels are all zero contributes no
row.

The channel columns and the combined-score column are named by the
operation's parameters: the two pinned STRING link files state their
channels in different columns, and the operation states what each call is
given, never what the files state.
"""

from typing import Any

from ekatlas import (
    Nullable,
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class StatedChannelEvidence(Shape):
    protein1: Selection[Nullable[str]]
    protein2: Selection[Nullable[str]]
    channel: Selection[str]
    channel_score: Selection[int]
    pair_score: Selection[Nullable[int]]


UNPIVOT_EVIDENCE_CHANNELS = RelationOperationSpec(
    name="unpivot_evidence_channels",
    output=StatedChannelEvidence,
    grain="one_per_input_row",
)

unpivot_evidence_channels = RelationOperation(UNPIVOT_EVIDENCE_CHANNELS)


def _channel_columns(plan: RowOperationDTO) -> list[str]:
    values: dict[str, Any] = {
        parameter.name: parameter.value for parameter in plan.parameters
    }
    channels = values.get("channels")
    if (
        not isinstance(channels, (list, tuple))
        or not channels
        or not all(
            isinstance(channel, str) and channel for channel in channels
        )
    ):
        raise ValueError(
            "the unpivot evidence channels operation requires a non-empty "
            "'channels' parameter of channel names"
        )
    return [str(channel) for channel in channels]


def _pair_score_column(plan: RowOperationDTO) -> str:
    values: dict[str, Any] = {
        parameter.name: parameter.value for parameter in plan.parameters
    }
    column = values.get("pair_score_column")
    if not isinstance(column, str) or not column:
        raise ValueError(
            "the unpivot evidence channels operation requires a non-empty "
            "'pair_score_column' parameter"
        )
    return column


class UnpivotEvidenceChannelsEmitter:
    """Emit one row per positive channel score the input states."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        pair_score = _pair_score_column(plan)
        branches = [
            (
                f'SELECT protein1, protein2, \'{channel}\' AS channel, '
                f'"{channel}" AS channel_score, '
                f'"{pair_score}" AS pair_score\n'
                f"FROM {relation}\n"
                f'WHERE "{channel}" > 0'
            )
            for channel in _channel_columns(plan)
        ]
        return "\nUNION ALL\n".join(branches) + "\n"


__all__ = [
    "UNPIVOT_EVIDENCE_CHANNELS",
    "StatedChannelEvidence",
    "UnpivotEvidenceChannelsEmitter",
    "unpivot_evidence_channels",
]
