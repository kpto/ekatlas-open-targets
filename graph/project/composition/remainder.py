"""The family's composition fragment.

Owned by this family's author: any adapters, operations, emitters or routes
its slices add compose here. The manifest aggregates this fragment; nobody
else edits it.

The remainder family contributes the two collection row operations the
clinical-target and gene-set slices compose — the drug-target pair
collection and the per-term gene collection — and the GAF decoder and the
XLSX sheet decoder the GO annotation and probe workbook assets read
through.
"""

from collections.abc import Mapping

from project.modules.collect_term_genes import (
    CollectGoTermGenesEmitter,
    CollectReactomeTermGenesEmitter,
)
from project.modules.collect_target_pair_links import (
    CollectTargetPairLinksEmitter,
)
from project.modules.goa_gaf import GoaGafExecutor, GoaGafPlanner
from project.modules.xlsx_sheet import XlsxSheetExecutor, XlsxSheetPlanner

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "collect_target_pair_links": CollectTargetPairLinksEmitter(),
    "collect_go_term_genes": CollectGoTermGenesEmitter(),
    "collect_reactome_term_genes": CollectReactomeTermGenesEmitter(),
}

PLANNERS: tuple = (GoaGafPlanner(), XlsxSheetPlanner())

EXECUTORS: tuple = (GoaGafExecutor(), XlsxSheetExecutor())
