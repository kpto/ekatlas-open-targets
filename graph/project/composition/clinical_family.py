"""The family's composition fragment.

Owned by this family's author: any adapters, operations, emitters or routes
its slices add compose here. The manifest aggregates this fragment; nobody
else edits it.

The clinical family contributes two source adapters — the TTD text export
decoder and the zip-compressed JSON document array decoder — and the
pair-study collection row operation the clinical_indication_pairs relation
composes.
"""

from collections.abc import Mapping

from project.modules.collect_pair_studies import CollectPairStudiesEmitter
from project.modules.ttd_text import TtdTextExecutor, TtdTextPlanner
from project.modules.zip_json_doc_array import (
    ZipJsonDocArrayExecutor,
    ZipJsonDocArrayPlanner,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "collect_pair_studies": CollectPairStudiesEmitter(),
}

PLANNERS: tuple = (TtdTextPlanner(), ZipJsonDocArrayPlanner())

EXECUTORS: tuple = (TtdTextExecutor(), ZipJsonDocArrayExecutor())
