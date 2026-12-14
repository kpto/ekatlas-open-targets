"""The evidence-rest family's composition fragment.

Owned by this family's author: any adapters, operations, emitters or routes
its slices add compose here. The manifest aggregates this fragment; nobody
else edits it.

The family's streams decode with the shipped readers — the engine's JSON
reader for the pinned ndjson-gzip evidence files, its Parquet reader for
the pre-shaped Atlas export — so this fragment composes no operations,
emitters, routes, planners or executors.
"""

from collections.abc import Mapping

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {}

PLANNERS: tuple = ()

EXECUTORS: tuple = ()
