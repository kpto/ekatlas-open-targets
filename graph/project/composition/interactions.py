"""The interactions family's composition fragment.

Owned by the interactions author: its source adapter and row operation
compose here. The manifest aggregates this fragment; nobody else edits it.
"""

from collections.abc import Mapping

from project.expression.score_as_number import SCORE_AS_NUMBER
from project.modules.score_as_number_emitter import ScoreAsNumberEmitter
from project.modules.string_links import StringLinksExecutor, StringLinksPlanner
from project.modules.unpivot_evidence_channels import (
    UnpivotEvidenceChannelsEmitter,
)

OPERATIONS: tuple = (SCORE_AS_NUMBER,)

OPERATOR_EMITTERS: tuple = (ScoreAsNumberEmitter(),)

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "unpivot_evidence_channels": UnpivotEvidenceChannelsEmitter(),
}

PLANNERS: tuple = (StringLinksPlanner(),)

EXECUTORS: tuple = (StringLinksExecutor(),)
