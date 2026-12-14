"""The CRISPR screens family's composition fragment.

Owned by this family's author: any adapters, operations, emitters or routes
its slices add compose here. The manifest aggregates this fragment; nobody
else edits it.

The CRISPRbrain screens contribute the screen-metadata document decoder and
the per-study hit-table decoder.
"""

from collections.abc import Mapping

from project.modules.crispr_brain_screens import (
    CrisprBrainScreensExecutor,
    CrisprBrainScreensPlanner,
)
from project.modules.crispr_brain_studies import (
    CrisprBrainStudiesExecutor,
    CrisprBrainStudiesPlanner,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {}

PLANNERS: tuple = (
    CrisprBrainScreensPlanner(),
    CrisprBrainStudiesPlanner(),
)

EXECUTORS: tuple = (
    CrisprBrainScreensExecutor(),
    CrisprBrainStudiesExecutor(),
)