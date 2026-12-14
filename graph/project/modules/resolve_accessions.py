"""Resolve the accessions ChEMBL components state to genes of the universe.

Two operations compose the resolution the ChEMBL slices read:

* ``collect_uniprot_gene_pairs`` reads the pinned Ensembl dump's gene links
  joined to their cross-references, external databases and stable
  identifiers, scoped to the gene links of genes on the platform's
  canonical chromosomes, and states the distinct (accession, gene) pairs the
  cross-references state for the two UniProt databases the slice declares —
  the accessions a ChEMBL component states under those databases;
* ``gene_identity_pairs`` reads the platform's gene universe and states each
  gene as its own accession, the release's second lookup: ChEMBL spells some
  targets as Ensembl gene identifiers rather than UniProt accessions, and
  those identifiers resolve to their own gene.

The operations state no scope beyond the joins that feed them: which
external databases count as UniProt, and which genes form the universe, are
declared in the row sources and the relation that reads them.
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


class AccessionGene(Shape):
    accession: Selection[str]
    gene: Selection[str]


class GeneLink(Shape):
    ensembl_id: Selection[int]
    accession: Selection[str]


COLLECT_UNIPROT_GENE_PAIRS = RelationOperationSpec(
    name="collect_uniprot_gene_pairs",
    output=AccessionGene,
    grain="one_per_group",
)

collect_uniprot_gene_pairs = RelationOperation(COLLECT_UNIPROT_GENE_PAIRS)

FLATTEN_GENE_LINKS = RelationOperationSpec(
    name="flatten_gene_links",
    output=GeneLink,
    grain="one_per_input_row",
)

flatten_gene_links = RelationOperation(FLATTEN_GENE_LINKS)

GENE_IDENTITY_PAIRS = RelationOperationSpec(
    name="gene_identity_pairs",
    output=AccessionGene,
    grain="one_per_input_row",
)

gene_identity_pairs = RelationOperation(GENE_IDENTITY_PAIRS)


class CollectUniprotGenePairsEmitter:
    """Emit the distinct accession-gene pairs the dump's xrefs state."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT DISTINCT
    "left"."left".accession AS accession,
    "right".stable_id AS gene
FROM {relation}
"""


class FlattenGeneLinksEmitter:
    """Emit the flat gene-link rows over the joined xref rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left"."left".ensembl_id AS ensembl_id,
    "left"."right".dbprimary_acc AS accession
FROM {relation}
"""


class GeneIdentityPairsEmitter:
    """Emit each universe gene as its own accession."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT stable_id AS accession, stable_id AS gene
FROM {relation}
"""


__all__ = [
    "COLLECT_UNIPROT_GENE_PAIRS",
    "FLATTEN_GENE_LINKS",
    "GENE_IDENTITY_PAIRS",
    "AccessionGene",
    "CollectUniprotGenePairsEmitter",
    "FlattenGeneLinksEmitter",
    "GeneIdentityPairsEmitter",
    "GeneLink",
    "collect_uniprot_gene_pairs",
    "flatten_gene_links",
    "gene_identity_pairs",
]
