"""The family's composition fragment.

Owned by this family's author: any adapters, operations, emitters or routes
its slices add compose here. The manifest aggregates this fragment; nobody
else edits it.

The GO and rE2G streams contribute the closed-bounds value operation and
its emitter, the OBO text stanza decoder and the rE2G file-set decoder.
"""

from collections.abc import Mapping

from project.expression.within_closed_bounds import WITHIN_CLOSED_BOUNDS
from project.modules.encode_re2g import (
    EncodeRe2gExecutor,
    EncodeRe2gPlanner,
)
from project.modules.go_obo import GoOboExecutor, GoOboPlanner
from project.modules.within_closed_bounds_emitter import (
    WithinClosedBoundsEmitter,
)

OPERATIONS = (WITHIN_CLOSED_BOUNDS,)

OPERATOR_EMITTERS = (WithinClosedBoundsEmitter(),)

ROW_SOURCE_ROUTES: Mapping[str, object] = {}

PLANNERS = (GoOboPlanner(), EncodeRe2gPlanner())

EXECUTORS = (GoOboExecutor(), EncodeRe2gExecutor())