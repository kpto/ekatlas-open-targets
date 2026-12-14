"""Unpivot the tractability bucket columns into (gene, bucket) rows.

The operation reads the tractability rows — one row per gene with its
stated bucket cells — and states one row per bucket column: the gene
identifier, the modality the column's name prefix states, the category the
column header states after its bucket number, and whether the cell states 1
(the gene is a member) or 0 (it is not). A column whose name does not carry
the declared shape fails the emission; no column is skipped and no row is
filtered.
"""

import re
from collections.abc import Sequence

from ekatlas import (
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)

#: The declared bucket-column shape: MODALITY_B{number}_{category}.
BUCKET_COLUMN = re.compile(r"^([A-Z]+)_B([0-9]+)_(.+)$")


class TractabilityBucket(Shape):
    ensembl_gene_id: Selection[str]
    modality: Selection[str]
    category: Selection[str]
    value: Selection[bool]


TRACTABILITY_BUCKET_UNPIVOT = RelationOperationSpec(
    name="tractability_bucket_unpivot",
    output=TractabilityBucket,
    grain="one_per_group",
)

tractability_bucket_unpivot = RelationOperation(TRACTABILITY_BUCKET_UNPIVOT)


class TractabilityBucketUnpivotEmitter:
    """Emit one row per stated bucket column of each gene row."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        branches: Sequence[str] = [
            self._branch(relation, member)
            for member in context.shape_for(plan.input)
            if member.name != "ensembl_gene_id"
        ]
        if not branches:
            raise ValueError(
                "the tractability bucket input states no bucket column; the "
                "unpivot reads bucket columns only"
            )
        return "\nUNION ALL\n".join(branches)

    def _branch(self, relation: str, member: object) -> str:
        name = getattr(member, "name")
        match = BUCKET_COLUMN.match(name)
        if match is None:
            raise ValueError(
                f"the tractability bucket input carries column {name!r}, "
                f"which states no modality and bucket number; the unpivot "
                f"reads columns named MODALITY_B<number>_<category>"
            )
        modality = match.group(1)
        category = match.group(3)
        quoted_name = '"' + name.replace('"', '""') + '"'
        return (
            "SELECT ensembl_gene_id AS ensembl_gene_id, "
            f"'{modality}' AS modality, "
            f"'{category.replace(chr(39), chr(39) * 2)}' AS category, "
            f"({quoted_name} = 1) AS value "
            f"FROM {relation}"
        )


__all__ = [
    "BUCKET_COLUMN",
    "TRACTABILITY_BUCKET_UNPIVOT",
    "TractabilityBucket",
    "TractabilityBucketUnpivotEmitter",
    "tractability_bucket_unpivot",
]
