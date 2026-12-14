"""The pinned FinnGen burden file's associations, keyed by a declared composition."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.source.gene_burden_finngen_rows import (
    GeneBurdenFinngenRows,
)

rows = GeneBurdenFinngenRows.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class GeneBurdenFinngenEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="gene_burden_finngen_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per variant-phenotype association the pinned "
                    "FinnGen burden file states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned FinnGen burden sub-source's associations: "
                    "every variant-phenotype association the file gives, with "
                    "the alleles, the sample count, the test, the effect size, "
                    "the standard error, the chi-squared statistic and the "
                    "negative log10 p-value the file states for it.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the phenotype code and the variant identifier "
                            "joined by a vertical bar — declared here, not an "
                            "accession the source states."
                        ),
                        Limitation(
                            "The file states association statistics without "
                            "any significance flag: the published burden stream "
                            "applies a Bonferroni-style significance policy "
                            "before a row counts as evidence; this relation "
                            "applies no such policy and states every row the "
                            "file states."
                        ),
                        Limitation(
                            "The phenotype code is the file's own text; no "
                            "phenotype-ontology mapping is performed here, and "
                            "nothing here supplies a disease identity."
                        ),
                        Limitation(
                            "The sample count is the file's own; the file states "
                            "no definition of which samples it counts, and "
                            "nothing here supplies one."
                        ),
                        Limitation(
                            "The direction of the effect is the file's signed "
                            "beta and the file's own test vocabulary; the "
                            "published stream's direction policy is not "
                            "re-run here, and nothing here supplies a direction "
                            "field."
                        ),
                        Limitation(
                            "The extra column is the file's own text with no "
                            "stated meaning; it is stated as the file states it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one variant-phenotype association the "
                        "pinned file states; no two rows share the phenotype "
                        "code and variant identifier composition."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.pheno.apply(
            concat,
            value_expression("|"),
            rows.shape.variant_id,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the phenotype code and the variant "
            "identifier joined by a vertical bar.",
        ),
        meaning=Omitted,
    )
    pheno = computed_field(
        rows.shape.pheno,
        definition=FieldDefinition(
            "The phenotype code the file states for the association, in "
            "FinnGen's own code text.",
        ),
        meaning=Omitted,
    )
    chrom = computed_field(
        rows.shape.chrom,
        definition=FieldDefinition(
            "The chromosome the file states for the variant.",
        ),
        meaning=Omitted,
    )
    genpos = computed_field(
        rows.shape.genpos,
        definition=FieldDefinition(
            "The genomic position the file states for the variant.",
        ),
        meaning=Omitted,
    )
    variant_id = computed_field(
        rows.shape.variant_id,
        definition=FieldDefinition(
            "The variant identifier the file states, composing the gene and "
            "the variant annotation.",
        ),
        meaning=Omitted,
    )
    allele0 = computed_field(
        rows.shape.allele0,
        definition=FieldDefinition(
            "The reference allele the file states for the variant.",
        ),
        meaning=Omitted,
    )
    allele1 = computed_field(
        rows.shape.allele1,
        definition=FieldDefinition(
            "The alternate allele the file states for the variant.",
        ),
        meaning=Omitted,
    )
    a1_freq = computed_field(
        rows.shape.a1_freq,
        definition=FieldDefinition(
            "The alternate allele frequency the file states.",
        ),
        meaning=Omitted,
    )
    n = computed_field(
        rows.shape.n,
        definition=FieldDefinition(
            "The sample count the file states for the association; the file "
            "states no definition of which samples it counts.",
        ),
        meaning=Omitted,
    )
    test = computed_field(
        rows.shape.test,
        definition=FieldDefinition(
            "The statistical test the file states for the association.",
        ),
        meaning=Omitted,
    )
    beta = computed_field(
        rows.shape.beta,
        definition=FieldDefinition(
            "The effect size the file states for the association.",
        ),
        meaning=Omitted,
    )
    standard_error = computed_field(
        rows.shape.standard_error,
        definition=FieldDefinition(
            "The standard error the file states for the association.",
        ),
        meaning=Omitted,
    )
    chisq = computed_field(
        rows.shape.chisq,
        definition=FieldDefinition(
            "The chi-squared statistic the file states.",
        ),
        meaning=Omitted,
    )
    log10p = computed_field(
        rows.shape.log10p,
        definition=FieldDefinition(
            "The negative log10 p-value the file states for the association.",
        ),
        meaning=Omitted,
    )
    extra = computed_field(
        rows.shape.extra,
        definition=FieldDefinition(
            "The extra column the file states, as its own text; the file gives "
            "it no stated meaning.",
        ),
        meaning=Omitted,
    )