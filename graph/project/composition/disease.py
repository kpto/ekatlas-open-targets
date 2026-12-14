"""The disease-namespace resolution fragments.

The two row operations that settle the disease namespace: same-label
collisions under the curated ontology priority, then cross-reference
equivalence under the declared guardrails. The manifest routes both through
the RowOperationRouter by operation name.
"""

from collections.abc import Mapping

from project.modules.coalesce_by_cross_reference import (
    CoalesceByCrossReferenceEmitter,
)
from project.modules.supersede_label_collisions import (
    SupersedeLabelCollisionsEmitter,
)

OPERATIONS: tuple = ()

OPERATOR_EMITTERS: tuple = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "supersede_label_collisions": SupersedeLabelCollisionsEmitter(),
    "coalesce_by_cross_reference": CoalesceByCrossReferenceEmitter(),
}

PLANNERS: tuple = ()

EXECUTORS: tuple = ()