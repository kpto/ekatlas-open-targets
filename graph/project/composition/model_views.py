"""The family's composition fragment.

Owned by this family's author: any adapters, operations, emitters or routes
its slices add compose here. The manifest aggregates this fragment; nobody
else edits it.
"""

from collections.abc import Mapping

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {}

PLANNERS: tuple = ()

EXECUTORS: tuple = ()