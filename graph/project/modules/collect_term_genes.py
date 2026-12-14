"""Collect the genes annotated per term, one operation per annotation regime.

Each operation reads the joined annotation rows of one regime — the GO
operation reads the rows joining the pinned GO annotation file's terms to
the platform's gene-symbol resolution, the Reactome operation the rows
joining the pinned Reactome annotation file's human pathways to the
platform's gene universe — and states one row per term with at least one
annotation: the deduplicated list of the genes the rows annotate to the
term. A term no row annotates is absent, not empty; a gene stated twice for
one term is stated once. The regime label is stated by the operation that
collects that regime's rows.

The operations carry no scope and no ordering policy: which annotations
reach them are declared in the row sources that feed them.
"""

from ekatlas import (
    Array,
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


class TermGenes(Shape):
    source: Selection[str]
    term_id: Selection[str]
    genes: Selection[Array[str]]


COLLECT_GO_TERM_GENES = RelationOperationSpec(
    name="collect_go_term_genes",
    output=TermGenes,
    grain="one_per_group",
)

collect_go_term_genes = RelationOperation(COLLECT_GO_TERM_GENES)

COLLECT_REACTOME_TERM_GENES = RelationOperationSpec(
    name="collect_reactome_term_genes",
    output=TermGenes,
    grain="one_per_group",
)

collect_reactome_term_genes = RelationOperation(COLLECT_REACTOME_TERM_GENES)

COLLECT_CHEMBL_CLASS_GENES = RelationOperationSpec(
    name="collect_chembl_class_genes",
    output=TermGenes,
    grain="one_per_group",
)

collect_chembl_class_genes = RelationOperation(COLLECT_CHEMBL_CLASS_GENES)


class CollectGoTermGenesEmitter:
    """Emit the deduplicated gene list per GO term of the annotation join."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT 'go' AS "source", "left".go_id AS term_id,
       list(DISTINCT "right".ensembl_gene_id) AS genes
FROM {relation}
GROUP BY "left".go_id
"""


class CollectReactomeTermGenesEmitter:
    """Emit the deduplicated gene list per human pathway of the join."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT 'reactome' AS "source", "left".pathway_id AS term_id,
       list(DISTINCT "left".gene_id) AS genes
FROM {relation}
GROUP BY "left".pathway_id
"""


class CollectChemblClassGenesEmitter:
    """Emit the deduplicated gene list per ChEMBL protein class.

    The operation reads the rows joining the pinned ChEMBL dump's
    component-class links to the component accessions and to the platform's
    accession resolution, and states one row per protein class with at
    least one annotated gene: the deduplicated genes the chain annotates to
    the class. A class no row annotates is absent, not empty.
    """

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT 'chembl_target_class' AS "source",
       CAST("left"."left".protein_class_id AS VARCHAR) AS term_id,
       list(DISTINCT "right".gene) AS genes
FROM {relation}
GROUP BY "left"."left".protein_class_id
"""


__all__ = [
    "COLLECT_CHEMBL_CLASS_GENES",
    "COLLECT_GO_TERM_GENES",
    "COLLECT_REACTOME_TERM_GENES",
    "CollectChemblClassGenesEmitter",
    "CollectGoTermGenesEmitter",
    "CollectReactomeTermGenesEmitter",
    "TermGenes",
    "collect_chembl_class_genes",
    "collect_go_term_genes",
    "collect_reactome_term_genes",
]
