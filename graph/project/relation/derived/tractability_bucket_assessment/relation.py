"""The tractability bucket assessments scoped to the platform's universe."""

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
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.modules.tractability_bucket_unpivot import (
    tractability_bucket_unpivot,
)
from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)
from project.relation.source.tractability_rows import TractabilityRows

bucket_rows = TractabilityRows.row_source().custom_op(
    tractability_bucket_unpivot,
)

scoped_rows = bucket_rows.join(
    CanonicalChromosomeGene.row_source(),
    on=lambda bucket, gene: (bucket.ensembl_gene_id, gene.stable_id),
    how="inner",
)

concat: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


class TractabilityBucketAssessment(DerivedRelation(scoped_rows)):
    options = DerivedRelationOptions(
        name="tractability_bucket_assessment",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per bucket assessment the pinned tractability "
                    "file states for a gene of the platform's gene universe"
                ),
                identity=("assessment_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's tractability bucket assessments: "
                    "for every gene the pinned file states within the "
                    "platform's gene universe, one row per bucket column the "
                    "file carries — the modality the column prefix names, "
                    "the category the column header names after its bucket "
                    "number, and whether the file states membership (1) or "
                    "non-membership (0).",
                    limitations=(
                        Limitation(
                            "The file states bucket membership as 0/1 flags "
                            "whose meanings live in the column headers "
                            "alone; the file states no definition of a "
                            "bucket, no expansion of the SM, AB, PR and OC "
                            "modality codes, and none of the judgements the "
                            "buckets aggregate.",
                        ),
                        Limitation(
                            "The scope is the platform's gene universe: the "
                            "file states 11 genes the pinned Ensembl "
                            "snapshot places off the canonical chromosomes "
                            "(GSTT1, HLA-DRB3, HLA-DRB4, LILRA3, six KIR "
                            "genes and OR8U9); they carry no assessment "
                            "here. The published reference table carries the "
                            "same 18,869 genes.",
                        ),
                        Limitation(
                            "The file's other 80 columns — the IDG family, "
                            "class and tier columns, GO terms, drug lists, "
                            "scores and predicted-tractability columns — "
                            "back no relation here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene's membership in one stated "
                        "bucket; no two rows share the gene, modality and "
                        "category composition."
                    ),
                    Claim(
                        "Every bucket cell the file states is 0 or 1: value "
                        "states membership, never an absence."
                    ),
                ),
            ),
        ),
    )

    assessment_key = computed_field(
        scoped_rows.shape.left.extract(lambda bucket: bucket.ensembl_gene_id)
        .apply(
            concat,
            value_expression("|"),
            scoped_rows.shape.left.extract(lambda bucket: bucket.modality),
            value_expression("|"),
            scoped_rows.shape.left.extract(lambda bucket: bucket.category),
        ),
        definition=FieldDefinition(
            "The declared assessment key: the gene identifier, modality and "
            "category joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    ensembl_gene_id = computed_field(
        scoped_rows.shape.left.extract(lambda bucket: bucket.ensembl_gene_id),
        definition=FieldDefinition(
            "The Ensembl gene identifier the file states for the "
            "assessment.",
        ),
        meaning=Omitted,
    )
    modality = computed_field(
        scoped_rows.shape.left.extract(lambda bucket: bucket.modality),
        definition=FieldDefinition(
            "The modality code the bucket column's prefix states.",
        ),
        meaning=Omitted,
    )
    category = computed_field(
        scoped_rows.shape.left.extract(lambda bucket: bucket.category),
        definition=FieldDefinition(
            "The category the bucket column header states after its bucket "
            "number.",
        ),
        meaning=Omitted,
    )
    value = computed_field(
        scoped_rows.shape.left.extract(lambda bucket: bucket.value),
        definition=FieldDefinition(
            "Whether the file states membership in the bucket: true where "
            "the cell states 1, false where it states 0.",
        ),
        meaning=Omitted,
    )
