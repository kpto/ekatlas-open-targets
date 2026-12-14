"""The annotation rows and the term collections gene_sets composes.

The GO part keeps the annotation rows whose stated relation is not negated
and joins them to the gene-symbol resolution within the platform's gene
universe; the Reactome part keeps the rows whose stated species is Homo
sapiens and joins their gene identifiers to the same universe. Each part's
term collection reads the joined rows directly and states one row per term:
the join's fan-out — several annotations to one term, several genes to one
pathway — is the collection's grain change, and the grouping states the
deduplicated genes per term.
"""

from project.modules.collect_term_genes import (
    collect_chembl_class_genes,
    collect_go_term_genes,
    collect_reactome_term_genes,
)
from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)
from project.relation.derived.gene_symbol_resolution.relation import (
    GeneSymbolResolution,
)
from project.relation.derived.uniprot_gene_resolution.relation import (
    UniprotGeneResolution,
)
from project.relation.source.chembl_component_class import (
    ChemblComponentClass,
)
from project.relation.source.chembl_component_sequences import (
    ChemblComponentSequences,
)
from project.relation.source.goa_human_annotations import GoaHumanAnnotations
from project.relation.source.reactome_gene_annotations import (
    ReactomeGeneAnnotations,
)

go_join = (
    GoaHumanAnnotations.row_source()
    .where(
        lambda annotation: annotation.stated_relation
        .alter_rows().drop_null()
        .before_separator("NOT|")
        .equals("")
        .not_(),
    )
    .join(
        GeneSymbolResolution.row_source(),
        on=lambda annotation, resolution: (
            annotation.object_symbol.alter_rows().drop_null(),
            resolution.symbol,
        ),
        how="inner",
    )
)

reactome_join = (
    ReactomeGeneAnnotations.row_source()
    .where(
        lambda annotation: annotation.species.alter_rows().drop_null()
        .equals("Homo sapiens"),
    )
    .join(
        CanonicalChromosomeGene.row_source(),
        on=lambda annotation, gene: (
            annotation.gene_id.alter_rows().drop_null(),
            gene.stable_id.alter_rows().drop_null(),
        ),
        how="inner",
    )
)

go_term_rows = go_join.custom_op(collect_go_term_genes)

reactome_term_rows = reactome_join.custom_op(collect_reactome_term_genes)

chembl_join = (
    ChemblComponentClass.row_source()
    .join(
        ChemblComponentSequences.row_source(),
        on=lambda link, seq: (link.component_id, seq.component_id),
        how="inner",
    )
    .join(
        UniprotGeneResolution.row_source(),
        on=lambda joined, resolution: (
            joined.right.extract(lambda seq: seq.accession),
            resolution.accession,
        ),
        how="inner",
    )
)

chembl_term_rows = chembl_join.custom_op(collect_chembl_class_genes)

gene_set_rows = go_term_rows.union(reactome_term_rows).union(chembl_term_rows)
