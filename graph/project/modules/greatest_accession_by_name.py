"""State the greatest accession the molecule index carries under each name.

The operation reads the molecule rows — one row per molecule with its
identifier and preferred name — and states one row per distinct lower-cased
name: the greatest accession the index carries under that name. A molecule
whose name is absent contributes no row; two molecules sharing a lower-cased
name contribute the greater accession once.

The operation states no scope and no identity rewriting: which molecules
reach it, and what the names resolve against, are declared in the row sources
that feed it.
"""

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


class NameAccession(Shape):
    drug_name: Selection[str]
    accession: Selection[str]


GREATEST_ACCESSION_BY_NAME = RelationOperationSpec(
    name="greatest_accession_by_name",
    output=NameAccession,
    grain="one_per_group",
)

greatest_accession_by_name = RelationOperation(GREATEST_ACCESSION_BY_NAME)


class GreatestAccessionByNameEmitter:
    """Emit the greatest accession per lower-cased name."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT lower(name) AS drug_name, max(id) AS accession
FROM {relation}
WHERE name IS NOT NULL
GROUP BY lower(name)
"""


__all__ = [
    "GREATEST_ACCESSION_BY_NAME",
    "GreatestAccessionByNameEmitter",
    "NameAccession",
    "greatest_accession_by_name",
]
