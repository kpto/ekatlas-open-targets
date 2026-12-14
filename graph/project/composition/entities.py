"""The entity-family composition fragment.

Owned by the entity author: any adapters, operations, emitters or routes its
slices add compose here. The manifest aggregates this fragment; nobody else
edits it.

The entity batch composes: the HPO annotation file's decoder (the shipped
readers cannot skip its comment header); the transitive closure the EFO
cell-root scope reads; the merge of the three biosample graph indices; the
stated-identifiers reader the phenotype-term index states; the value
collector the phenotype-term parents group through; the annotation counter
the disease-phenotype pairs group through; and the human-side anchor of the
Compara homology pairs.
"""

from collections.abc import Mapping

from project.modules.stated_identifiers import (
    StatedIdentifiersEmitter,
)
from project.modules.anchor_human_pairs import AnchorHumanPairsEmitter
from project.modules.collect_grouped_values import (
    CollectGroupedValuesEmitter,
)
from project.modules.count_pair_annotations import CountPairAnnotationsEmitter
from project.modules.explode_cross_references import (
    ExplodeCrossReferencesEmitter,
)
from project.modules.hpoa_tsv import HpoaTsvExecutor, HpoaTsvPlanner
from project.modules.merge_biosample_indices import (
    MergeBiosampleIndicesEmitter,
)
from project.modules.transitive_closure import TransitiveClosureEmitter

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "transitive_closure": TransitiveClosureEmitter(),
    "merge_biosample_indices": MergeBiosampleIndicesEmitter(),
    "stated_identifiers": StatedIdentifiersEmitter(),
    "collect_grouped_values": CollectGroupedValuesEmitter(),
    "count_pair_annotations": CountPairAnnotationsEmitter(),
    "anchor_human_pairs": AnchorHumanPairsEmitter(),
    "explode_cross_references": ExplodeCrossReferencesEmitter(),
}

PLANNERS = (HpoaTsvPlanner(),)

EXECUTORS = (HpoaTsvExecutor(),)