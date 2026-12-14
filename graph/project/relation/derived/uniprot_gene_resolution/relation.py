"""The accession-to-gene resolution the pinned Ensembl cross-references state."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.modules.resolve_accessions import (
    collect_uniprot_gene_pairs,
    flatten_gene_links,
    gene_identity_pairs,
)
from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)
from project.relation.source.ensembl_external_db import EnsemblExternalDb
from project.relation.source.ensembl_gene import EnsemblGene
from project.relation.source.ensembl_object_xref import EnsemblObjectXref
from project.relation.source.ensembl_xref import EnsemblXref

uniprot_databases = EnsemblExternalDb.row_source().where(
    lambda db: db.db_name.alter_rows().drop_null().equals("Uniprot_gn"),
)

gene_links = (
    EnsemblObjectXref.row_source()
    .where(
        lambda link: link.ensembl_object_type.alter_rows().drop_null()
        .equals("Gene"),
    )
    .join(
        EnsemblXref.row_source(),
        on=lambda link, xref: (link.xref_id, xref.xref_id),
        how="inner",
    )
    .join(
        uniprot_databases,
        on=lambda joined, db: (
            joined.right.extract(lambda xref: xref.external_db_id),
            db.external_db_id,
        ),
        how="inner",
    )
    .custom_op(flatten_gene_links)
    .join(
        EnsemblGene.row_source(),
        on=lambda link, gene: (
            link.ensembl_id,
            gene.gene_id,
        ),
        how="inner",
    )
    .join(
        CanonicalChromosomeGene.row_source(),
        on=lambda joined, universe: (
            joined.right.extract(lambda gene: gene.stable_id),
            universe.stable_id.alter_rows().drop_null(),
        ),
        how="inner",
    )
)

rows = gene_links.custom_op(collect_uniprot_gene_pairs).union(
    CanonicalChromosomeGene.row_source().custom_op(gene_identity_pairs),
    all=False,
)


class UniprotGeneResolution(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="uniprot_gene_resolution",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per (accession, gene) pair the pinned Ensembl "
                    "cross-references state for the declared gene-level "
                    "UniProt database within the platform's gene universe, "
                    "together with each universe gene stated as its own "
                    "accession"
                ),
                identity=("accession", "gene"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the ChEMBL slices their accession resolution: "
                    "the accessions a ChEMBL component states resolve to "
                    "genes of the platform's universe through the pinned "
                    "Ensembl snapshot's gene-level UniProt accessions, "
                    "and — the release's second lookup — each universe "
                    "gene stated as its own accession where ChEMBL spells "
                    "a target as an Ensembl identifier.",
                    limitations=(
                        Limitation(
                            "The release resolves ChEMBL accessions "
                            "through its target dataset's protein "
                            "identifiers (uniprot_swissprot, "
                            "uniprot_trembl and uniprot_obsolete); this "
                            "resolution reads the pinned Ensembl 116 core "
                            "dump's Uniprot_gn gene links instead — the "
                            "dump's gene-level UniProt accession linkage. "
                            "The dump's protein-level UniProt xrefs "
                            "(Uniprot/SWISSPROT, Uniprot/SPTREMBL) hang "
                            "off Translation objects this graph does not "
                            "decode, and it states no obsolete UniProt "
                            "database; the two paths are not reconciled.",
                        ),
                        Limitation(
                            "The resolution is scoped to the platform's "
                            "canonical-chromosome universe; a gene outside "
                            "the universe resolves to no accession here, "
                            "whatever cross-references exist for it.",
                        ),
                        Limitation(
                            "An accession may state several genes and a "
                            "gene may carry several accessions; the pair "
                            "is the grain, and the resolution states no "
                            "preference among a gene's accessions.",
                        ),
                        Limitation(
                            "The identity pairs state each universe gene "
                            "as its own accession because the release's "
                            "lookup also accepts Ensembl identifiers "
                            "spelled as accessions; no other spelling of "
                            "an accession is re-derived.",
                        ),
                        Limitation(
                            "The cross-references are Ensembl 116's; an "
                            "accession current only in another UniProt "
                            "release is not stated here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one (accession, gene) pair; no two "
                        "rows share the accession and gene pair.",
                    ),
                    Claim(
                        "Every stated gene is a gene of the platform's "
                        "canonical-chromosome universe.",
                    ),
                ),
            ),
        ),
    )

    accession = computed_field(
        rows.shape.accession,
        definition=FieldDefinition(
            "The accession a ChEMBL component can state: a UniProt "
            "accession the pinned cross-references state for a universe "
            "gene, or a universe gene's own Ensembl identifier where the "
            "target is spelled as one.",
        ),
        meaning=Omitted,
    )
    gene = computed_field(
        rows.shape.gene,
        definition=FieldDefinition(
            "The Ensembl stable identifier of the universe gene the "
            "accession resolves to.",
        ),
        meaning=Omitted,
    )
