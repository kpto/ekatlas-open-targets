"""Anchor every stated homology pair on the human gene side.

The operation reads the Compara rows the tables state — one row per pair,
with the query side and the homologue side each named by gene, species and
identity — and states the pairs with the human gene always the query:

* a row whose query side is human is stated as it stands;
* a row whose homologue side is human and whose query side is not is stated
  with the sides exchanged, the homologue becoming the query;
* a row whose both sides are human and whose type is a paralogue type is
  stated a second time, exchanged — the release anchors human-human
  paralogues in both directions, so each gene states the other.

The operation exchanges sides and states the identity percentages as the
doubles the tables state — an identity cell the table leaves empty is the
absent value — and passes the high-confidence flag through as the string the
table states. It carries no species scope and no universe restriction: those
are declared in the row sources that feed it.
"""

from collections.abc import Sequence

from ekatlas import (
    Nullable,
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

HUMAN = "homo_sapiens"


class HumanAnchoredPair(Shape):
    query_gene: Selection[str]
    homologue_gene: Selection[str]
    homology_type: Selection[str]
    homologue_species: Selection[str]
    is_high_confidence: Selection[str]
    query_percentage_identity: Selection[Nullable[float]]
    target_percentage_identity: Selection[Nullable[float]]


ANCHOR_HUMAN_PAIRS = RelationOperationSpec(
    name="anchor_human_pairs",
    output=HumanAnchoredPair,
    grain="one_per_group",
)

anchor_human_pairs = RelationOperation(ANCHOR_HUMAN_PAIRS)


class AnchorHumanPairsEmitter:
    """Emit the human-anchored pairs over the stated Compara rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    gene_stable_id AS query_gene,
    homology_gene_stable_id AS homologue_gene,
    homology_type,
    homology_species AS homologue_species,
    is_high_confidence,
    identity AS query_percentage_identity,
    homology_identity AS target_percentage_identity
FROM {relation}
WHERE species = '{HUMAN}'
UNION ALL
SELECT
    homology_gene_stable_id AS query_gene,
    gene_stable_id AS homologue_gene,
    homology_type,
    species AS homologue_species,
    is_high_confidence,
    homology_identity AS query_percentage_identity,
    identity AS target_percentage_identity
FROM {relation}
WHERE (species = '{HUMAN}'
       AND homology_type IN ('other_paralog', 'within_species_paralog'))
   OR (species <> '{HUMAN}' AND homology_species = '{HUMAN}')
"""


__all__ = [
    "ANCHOR_HUMAN_PAIRS",
    "AnchorHumanPairsEmitter",
    "HumanAnchoredPair",
    "anchor_human_pairs",
]