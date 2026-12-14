"""The gene universe scoped to canonical human chromosomes."""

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

from project.relation.source.ensembl_gene import EnsemblGene
from project.relation.source.ensembl_seq_region import EnsemblSeqRegion

gene_rows = EnsemblGene.row_source()
canonical_region_rows = EnsemblSeqRegion.row_source().where(
    lambda region: region.name.alter_rows().drop_null().equals("1")
    .or_(region.name.alter_rows().drop_null().equals("2"))
    .or_(region.name.alter_rows().drop_null().equals("3"))
    .or_(region.name.alter_rows().drop_null().equals("4"))
    .or_(region.name.alter_rows().drop_null().equals("5"))
    .or_(region.name.alter_rows().drop_null().equals("6"))
    .or_(region.name.alter_rows().drop_null().equals("7"))
    .or_(region.name.alter_rows().drop_null().equals("8"))
    .or_(region.name.alter_rows().drop_null().equals("9"))
    .or_(region.name.alter_rows().drop_null().equals("10"))
    .or_(region.name.alter_rows().drop_null().equals("11"))
    .or_(region.name.alter_rows().drop_null().equals("12"))
    .or_(region.name.alter_rows().drop_null().equals("13"))
    .or_(region.name.alter_rows().drop_null().equals("14"))
    .or_(region.name.alter_rows().drop_null().equals("15"))
    .or_(region.name.alter_rows().drop_null().equals("16"))
    .or_(region.name.alter_rows().drop_null().equals("17"))
    .or_(region.name.alter_rows().drop_null().equals("18"))
    .or_(region.name.alter_rows().drop_null().equals("19"))
    .or_(region.name.alter_rows().drop_null().equals("20"))
    .or_(region.name.alter_rows().drop_null().equals("21"))
    .or_(region.name.alter_rows().drop_null().equals("22"))
    .or_(region.name.alter_rows().drop_null().equals("X"))
    .or_(region.name.alter_rows().drop_null().equals("Y"))
    .or_(region.name.alter_rows().drop_null().equals("MT"))
)

chromosome_rows = gene_rows.join(
    canonical_region_rows,
    on=lambda gene, region: (gene.seq_region_id, region.seq_region_id),
    how="inner",
)


class CanonicalChromosomeGene(DerivedRelation(chromosome_rows)):
    options = DerivedRelationOptions(
        name="canonical_chromosome_gene",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per Ensembl gene that the pinned dump places on a "
                    "canonical human chromosome (1-22, X, Y, MT)"
                ),
                identity=("stable_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the gene universe the platform scopes to: every "
                    "gene the pinned Ensembl snapshot places on a canonical "
                    "human chromosome, named by the stable identifier the "
                    "dump gives it.",
                    limitations=(
                        Limitation(
                            "Genes on patch, scaffold and alternative "
                            "sequence regions are outside this universe; "
                            "their absence here is the scope, not a "
                            "judgement about the gene."
                        ),
                        Limitation(
                            "The universe is the pinned snapshot's; it does "
                            "not state current Ensembl content, and a gene's "
                            "presence here claims nothing about its "
                            "importance, druggability or safety."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one Ensembl gene on a canonical "
                        "chromosome; its stable identifier names the gene.",
                    ),
                ),
            ),
        ),
    )

    stable_id = computed_field(
        chromosome_rows.shape.left.extract(lambda gene: gene.stable_id),
        definition=FieldDefinition("The gene's Ensembl stable identifier."),
        meaning=Omitted,
    )
    gene_id = computed_field(
        chromosome_rows.shape.left.extract(lambda gene: gene.gene_id),
        definition=FieldDefinition(
            "The dump's internal gene row identifier — the dump's own key, "
            "not a platform identity; the transcripts join on it.",
        ),
        meaning=Omitted,
    )