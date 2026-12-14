"""The gene symbol resolutions the platform declares."""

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

from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)
from project.relation.source.hgnc_gene import HgncGene

resolution_rows = HgncGene.row_source().join(
    CanonicalChromosomeGene.row_source(),
    on=lambda gene, universe: (
        gene.ensembl_gene_id.alter_rows().drop_null(),
        universe.stable_id.alter_rows().drop_null(),
    ),
    how="inner",
)


class GeneSymbolResolution(DerivedRelation(resolution_rows)):
    options = DerivedRelationOptions(
        name="gene_symbol_resolution",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene symbol the pinned catalogue resolves "
                    "within the canonical-chromosome gene universe"
                ),
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the gene symbol resolutions the platform "
                    "declares: every symbol the pinned gene catalogue "
                    "states and the Ensembl gene identifier it names, "
                    "within the gene universe the platform scopes to.",
                    limitations=(
                        Limitation(
                            "A symbol the catalogue states without an "
                            "Ensembl gene identifier resolves to nothing "
                            "here: the pinned snapshot states 2,659 such "
                            "symbols."
                        ),
                        Limitation(
                            "A symbol the catalogue does not state resolves "
                            "to nothing here whatever another source says "
                            "about it."
                        ),
                        Limitation(
                            "A gene the pinned Ensembl snapshot places off "
                            "the canonical chromosomes resolves to nothing "
                            "here; its absence is the universe's scope, not "
                            "a judgement about the gene."
                        ),
                        Limitation(
                            "The pinned catalogue states each symbol once, "
                            "so no symbol-collision policy is needed here; "
                            "a snapshot stating one symbol for several "
                            "genes would need one declared before it could "
                            "resolve them."
                        ),
                        Limitation(
                            "The resolution states identity only: a resolved "
                            "symbol asserts nothing about the gene's "
                            "importance, druggability or safety."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene symbol naming one Ensembl gene "
                        "of the universe; no two rows state one symbol."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        resolution_rows.shape.left.extract(
            lambda gene: gene.symbol,
        ).alter_rows().drop_null(),
        definition=FieldDefinition(
            "The gene symbol the catalogue states for the resolution.",
        ),
        meaning=Omitted,
    )
    ensembl_gene_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda gene: gene.ensembl_gene_id,
        ).alter_rows().drop_null(),
        definition=FieldDefinition(
            "The Ensembl gene identifier the catalogue names for the "
            "symbol.",
        ),
        meaning=Omitted,
    )
