"""The pinned-snapshot decode layer: shared value operation and source adapters.

The curie operation reads the CURIE a node URL names; the adapters decode the
Ensembl core dump's headerless positional TSVs, OBO Graph JSON documents and
JSON document arrays. Every family may build on these parts.
"""

from collections.abc import Mapping

from project.expression.curie import CURIE
from project.modules.curie_emitter import CurieEmitter
from project.modules.ensembl_dump import EnsemblDumpExecutor, EnsemblDumpPlanner
from project.modules.json_doc_array import (
    JsonDocArrayExecutor,
    JsonDocArrayPlanner,
)
from project.modules.obo_graph_json import OboGraphExecutor, OboGraphPlanner

OPERATIONS = (CURIE,)

OPERATOR_EMITTERS = (CurieEmitter(),)

ROW_SOURCE_ROUTES: Mapping[str, object] = {}

PLANNERS = (EnsemblDumpPlanner(), OboGraphPlanner(), JsonDocArrayPlanner())

EXECUTORS = (EnsemblDumpExecutor(), OboGraphExecutor(), JsonDocArrayExecutor())