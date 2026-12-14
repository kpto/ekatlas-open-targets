"""The evidence-adapter family's composition fragment.

Owned by the evidence-adapter author: its adapters' planners/executors (and
any operations/emitters/routes it adds) compose here. The manifest aggregates
this fragment; nobody else edits it.
"""

from collections.abc import Mapping

from project.modules.csv_preamble import (
    CsvPreambleExecutor,
    CsvPreamblePlanner,
)
from project.modules.headerless_tsv import (
    HeaderlessTsvExecutor,
    HeaderlessTsvPlanner,
)
from project.modules.orphanet_xml import (
    OrphanetXmlExecutor,
    OrphanetXmlPlanner,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {}

PLANNERS: tuple = (
    CsvPreamblePlanner(),
    OrphanetXmlPlanner(),
    HeaderlessTsvPlanner(),
)

EXECUTORS: tuple = (
    CsvPreambleExecutor(),
    OrphanetXmlExecutor(),
    HeaderlessTsvExecutor(),
)