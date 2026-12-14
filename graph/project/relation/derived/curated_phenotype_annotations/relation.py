"""The ClinPGx annotations with their drug mentions and the curated phenotype readings the pinned lookup states."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Array,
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
    Selection,
    Shape,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions import Operation

from project.relation.source.clinpgx_annotations import (
    ClinpgxAnnotations,
    ClinpgxDrugMention,
)
from project.relation.source.phenotype_curation_lookups import (
    PhenotypeCurationLookups,
)


class CuratedPhenotypeText(Shape):
    genotypeAnnotationText: Selection[str | None]
    phenotypeText: Selection[str]


class AnnotationDrugMention(Shape):
    studyId: Selection[str | None]
    evidenceLevel: Selection[str | None]
    literature: Selection[Nullable[Array[str]]]
    genotype: Selection[str | None]
    genotypeAnnotationText: Selection[str | None]
    drugs: Selection[Nullable[ClinpgxDrugMention]]
    pgxCategory: Selection[str | None]
    phenotypeText: Selection[str | None]
    phenotypeFromSourceId: Selection[str | None]
    genotypeId: Selection[str | None]
    haplotypeId: Selection[str | None]
    haplotypeFromSourceId: Selection[str | None]
    variantRsId: Selection[str | None]
    variantFunctionalConsequenceId: Selection[str | None]
    targetFromSourceId: Selection[str | None]
    directionality: Selection[str | None]


curated_lookup_rows = PhenotypeCurationLookups.row_source().unnest(
    lambda lookup: lookup.phenotypeText,
    out=CuratedPhenotypeText,
)

mention_rows = ClinpgxAnnotations.row_source().unnest(
    lambda annotation: annotation.drugs,
    out=AnnotationDrugMention,
)

annotation_rows = mention_rows.join(
    curated_lookup_rows,
    on=lambda mention, curated: (
        mention.genotypeAnnotationText,
        curated.genotypeAnnotationText,
    ),
    how="left",
).distinct()

array_join: Operation[
    [Selection[Nullable[Array[str]]], Selection[str]],
    str | None,
] = Operation(DEFAULT_OPERATIONS["join"])

concat_a: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])

concat_b: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])

concat_final: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


class CuratedPhenotypeAnnotations(DerivedRelation(annotation_rows)):
    options = DerivedRelationOptions(
        name="curated_phenotype_annotations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per ClinPGx annotation, drug-name mention "
                    "and curated phenotype reading the pinned file and "
                    "lookup state"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the ClinPGx annotations with their drug "
                    "mentions and curated phenotype readings: every "
                    "genotype annotation the pinned file states, each with "
                    "the drug names it mentions and the phenotype reading "
                    "the pinned curation lookup states for its annotation "
                    "text, keeping ClinPGx's own phenotype text and "
                    "identifier alongside the curated reading.",
                    limitations=(
                        Limitation(
                            "The curated readings are the hand-maintained "
                            "lookup's claim, not ClinPGx's; the lookup "
                            "bounds the phenotype vocabulary, and an "
                            "annotation text the lookup does not state "
                            "keeps its annotation with no curated reading "
                            "— none in this release: the mirror's unparsed "
                            "text dump is empty."
                        ),
                        Limitation(
                            "The release replaces ClinPGx's own phenotype "
                            "text and MONDO identifier with the curated "
                            "reading; this relation keeps ClinPGx's own "
                            "text and identifier alongside the curated "
                            "reading, because the replacement is the "
                            "release's policy and not the source's "
                            "content."
                        ),
                        Limitation(
                            "The lookup states no row identifier: an "
                            "annotation text may appear more than once, "
                            "with different curated reading lists, and an "
                            "annotation whose text does so keeps one row "
                            "per stated reading."
                        ),
                        Limitation(
                            "A lookup text stating an empty reading list "
                            "contributes no reading; an annotation whose "
                            "text states only empty lists keeps its "
                            "mentions with no curated reading."
                        ),
                        Limitation(
                            "The file states no row identifier: the "
                            "evidence key is the declared composition of "
                            "every field this relation states — the "
                            "annotation's fields, the drug name and the "
                            "curated reading, the literature list joined "
                            "as text — a change to any part names a "
                            "different annotation reading; parts the "
                            "source leaves unstated enter the composition "
                            "as empty text."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one ClinPGx annotation, drug-name "
                        "mention and curated reading; no two rows share "
                        "the evidence-key composition."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        concat_final(
            concat_a(
                annotation_rows.shape.left.extract(
                    lambda mention: mention.studyId,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.evidenceLevel,
                ).default_to(""),
                value_expression("|"),
                array_join(
                    annotation_rows.shape.left.extract(
                        lambda mention: mention.literature,
                    ),
                    value_expression(","),
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.genotype,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.genotypeAnnotationText,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.phenotypeText,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.phenotypeFromSourceId,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.pgxCategory,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.genotypeId,
                ).default_to(""),
            ),
            value_expression("|"),
            concat_b(
                annotation_rows.shape.left.extract(
                    lambda mention: mention.haplotypeId,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.haplotypeFromSourceId,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.variantRsId,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: (
                        mention.variantFunctionalConsequenceId
                    ),
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.targetFromSourceId,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.directionality,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.left.extract(
                    lambda mention: mention.drugs,
                ).extract(
                    lambda drug: drug.drugFromSource,
                ).default_to(""),
                value_expression("|"),
                annotation_rows.shape.right.extract(
                    lambda curated: curated.phenotypeText,
                ).default_to(""),
            ),
        ),
        definition=FieldDefinition(
            "The declared evidence key: the annotation's stated fields, "
            "the drug name and the curated phenotype reading joined by "
            "vertical bars, the literature list joined as text.",
        ),
        meaning=Omitted,
    )
    study_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.studyId,
        ),
        definition=FieldDefinition(
            "The study identifier the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    evidence_level = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.evidenceLevel,
        ),
        definition=FieldDefinition(
            "The evidence-level label the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.literature,
        ),
        definition=FieldDefinition(
            "The literature identifiers the file states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    genotype = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.genotype,
        ),
        definition=FieldDefinition(
            "The genotype the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    genotype_annotation_text = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.genotypeAnnotationText,
        ),
        definition=FieldDefinition(
            "The genotype-annotation text the file states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    phenotype_text = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.phenotypeText,
        ),
        definition=FieldDefinition(
            "The phenotype text ClinPGx itself states for the annotation.",
        ),
        meaning=Omitted,
    )
    phenotype_from_source_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.phenotypeFromSourceId,
        ),
        definition=FieldDefinition(
            "The phenotype identifier ClinPGx itself states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    drug_name = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.drugs,
        ).extract(
            lambda drug: drug.drugFromSource,
        ),
        definition=FieldDefinition(
            "The drug name ClinPGx states for the mention.",
        ),
        meaning=Omitted,
    )
    curated_phenotype = computed_field(
        annotation_rows.shape.right.extract(
            lambda curated: curated.phenotypeText,
        ),
        definition=FieldDefinition(
            "The curated phenotype reading the lookup states for the "
            "annotation text; absent where the lookup states no reading "
            "for it.",
        ),
        meaning=Omitted,
    )
    pgx_category = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.pgxCategory,
        ),
        definition=FieldDefinition(
            "The pharmacogenomic-category label the file states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    genotype_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.genotypeId,
        ),
        definition=FieldDefinition(
            "The genotype identifier the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    haplotype_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.haplotypeId,
        ),
        definition=FieldDefinition(
            "The haplotype identifier the file states for the annotation, "
            "when it states one.",
        ),
        meaning=Omitted,
    )
    haplotype_from_source_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.haplotypeFromSourceId,
        ),
        definition=FieldDefinition(
            "The source haplotype identifier the file states for the "
            "annotation, when it states one.",
        ),
        meaning=Omitted,
    )
    variant_rs_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.variantRsId,
        ),
        definition=FieldDefinition(
            "The dbSNP rs identifier the file states for the annotation's "
            "variant.",
        ),
        meaning=Omitted,
    )
    variant_functional_consequence_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.variantFunctionalConsequenceId,
        ),
        definition=FieldDefinition(
            "The sequence-ontology consequence identifier the file states "
            "for the annotation's variant.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.targetFromSourceId,
        ),
        definition=FieldDefinition(
            "The target identifier the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    directionality = computed_field(
        annotation_rows.shape.left.extract(
            lambda mention: mention.directionality,
        ),
        definition=FieldDefinition(
            "The directionality label the file states for the annotation, "
            "when it states one.",
        ),
        meaning=Omitted,
    )
