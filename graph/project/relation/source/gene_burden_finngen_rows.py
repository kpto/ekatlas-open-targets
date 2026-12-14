"""The variant-phenotype associations the pinned FinnGen file states.

The file states no row identifier of its own, so this relation states no
contract; the evidence relation that declares the composition it keys on
carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.gene_burden_finngen import GeneBurdenFinngen


class GeneBurdenFinngenRows(SourceRelation[GeneBurdenFinngen]):
    options = SourceRelationOptions(
        name="gene_burden_finngen_rows",
        contract=Omitted,
    )

    pheno: Field[str] = field(
        name="PHENO",
        definition=FieldDefinition(
            value=(
                "The phenotype code the file states for the association, in "
                "FinnGen's own code text."
            ),
            null_meaning="The file states no phenotype code for this row.",
        ),
        meaning=Omitted,
    )
    chrom: Field[int] = field(
        name="CHROM",
        definition=FieldDefinition(
            value="The chromosome the file states for the variant.",
            null_meaning="The file states no chromosome for this row.",
        ),
        meaning=Omitted,
    )
    genpos: Field[int] = field(
        name="GENPOS",
        definition=FieldDefinition(
            value="The genomic position the file states for the variant.",
            null_meaning="The file states no genomic position for this row.",
        ),
        meaning=Omitted,
    )
    variant_id: Field[str] = field(
        name="ID",
        definition=FieldDefinition(
            value=(
                "The variant identifier the file states, composing the gene "
                "and the variant annotation."
            ),
            null_meaning="The file states no variant identifier for this row.",
        ),
        meaning=Omitted,
    )
    allele0: Field[str] = field(
        name="ALLELE0",
        definition=FieldDefinition(
            value="The reference allele the file states for the variant.",
            null_meaning="The file states no reference allele for this row.",
        ),
        meaning=Omitted,
    )
    allele1: Field[str] = field(
        name="ALLELE1",
        definition=FieldDefinition(
            value="The alternate allele the file states for the variant.",
            null_meaning="The file states no alternate allele for this row.",
        ),
        meaning=Omitted,
    )
    a1_freq: Field[float] = field(
        name="A1FREQ",
        definition=FieldDefinition(
            value="The alternate allele frequency the file states.",
            null_meaning="The file states no allele frequency for this row.",
        ),
        meaning=Omitted,
    )
    n: Field[int] = field(
        name="N",
        definition=FieldDefinition(
            value=(
                "The sample count the file states for the association; the "
                "file states no definition of which samples it counts."
            ),
            null_meaning="The file states no sample count for this row.",
        ),
        meaning=Omitted,
    )
    test: Field[str] = field(
        name="TEST",
        definition=FieldDefinition(
            value="The statistical test the file states for the association.",
            null_meaning="The file states no test for this row.",
        ),
        meaning=Omitted,
    )
    beta: Field[float] = field(
        name="BETA",
        definition=FieldDefinition(
            value="The effect size the file states for the association.",
            null_meaning="The file states no effect size for this row.",
        ),
        meaning=Omitted,
    )
    standard_error: Field[float] = field(
        name="SE",
        definition=FieldDefinition(
            value="The standard error the file states for the association.",
            null_meaning="The file states no standard error for this row.",
        ),
        meaning=Omitted,
    )
    chisq: Field[float] = field(
        name="CHISQ",
        definition=FieldDefinition(
            value="The chi-squared statistic the file states.",
            null_meaning="The file states no chi-squared statistic for this row.",
        ),
        meaning=Omitted,
    )
    log10p: Field[float] = field(
        name="LOG10P",
        definition=FieldDefinition(
            value=(
                "The negative log10 p-value the file states for the "
                "association."
            ),
            null_meaning=(
                "The file states no p-value for this row."
            ),
        ),
        meaning=Omitted,
    )
    extra: Field[str] = field(
        name="EXTRA",
        definition=FieldDefinition(
            value=(
                "The extra column the file states, as its own text; the file "
                "gives it no stated meaning."
            ),
            null_meaning="The file states no extra value for this row.",
        ),
        meaning=Omitted,
    )