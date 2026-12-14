"""The genotype annotations the pinned ClinPGx file states.

The file states no row identity of its own — a genotype identifier labels a
variant or haplotype, not an annotation row — so this relation states no
contract; the curated-annotation relation that declares the composition it
keys on carries the contract. The field attributes carry the file's own
camelCase keys, which the drug family's expansion shapes read by name.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.clinpgx_annotation import ClinpgxAnnotation


class ClinpgxDrugMention(Struct):
    drugFromSource: Field[str] = field(
        name="drugFromSource",
        definition=FieldDefinition(
            value="The drug name the annotation states.",
            null_meaning="The annotation states no drug name.",
        ),
        meaning=Omitted,
    )


class ClinpgxAnnotations(SourceRelation[ClinpgxAnnotation]):
    options = SourceRelationOptions(
        name="clinpgx_annotations",
        contract=Omitted,
    )

    studyId: Field[str] = field(
        name="studyId",
        definition=FieldDefinition(
            value=(
                "The study identifier the file states for the annotation."
            ),
            null_meaning="The file states no study identifier.",
        ),
        meaning=Omitted,
    )
    evidenceLevel: Field[str] = field(
        name="evidenceLevel",
        definition=FieldDefinition(
            value=(
                "The evidence-level label the file states for the "
                "annotation."
            ),
            null_meaning="The file states no evidence level.",
        ),
        meaning=Omitted,
    )
    literature: Field[Array[str]] = field(
        name="literature",
        definition=FieldDefinition(
            value=(
                "The literature identifiers the file states for the "
                "annotation."
            ),
            null_meaning="The file states no literature identifier.",
        ),
        meaning=Omitted,
    )
    genotype: Field[str] = field(
        name="genotype",
        definition=FieldDefinition(
            value="The genotype the file states for the annotation.",
            null_meaning="The file states no genotype.",
        ),
        meaning=Omitted,
    )
    genotypeAnnotationText: Field[str] = field(
        name="genotypeAnnotationText",
        definition=FieldDefinition(
            value=(
                "The genotype-annotation text the file states for the "
                "annotation."
            ),
            null_meaning=(
                "The file states no genotype-annotation text."
            ),
        ),
        meaning=Omitted,
    )
    drugs: Field[Array[ClinpgxDrugMention | None]] = field(
        name="drugs",
        definition=FieldDefinition(
            value=(
                "The drug mentions the annotation states, each naming the "
                "drug by name."
            ),
            null_meaning="The annotation states no drug mention.",
        ),
        meaning=Omitted,
    )
    pgxCategory: Field[str] = field(
        name="pgxCategory",
        definition=FieldDefinition(
            value=(
                "The pharmacogenomic-category label the file states for "
                "the annotation."
            ),
            null_meaning="The file states no pharmacogenomic category.",
        ),
        meaning=Omitted,
    )
    phenotypeText: Field[str] = field(
        name="phenotypeText",
        definition=FieldDefinition(
            value=(
                "The phenotype text ClinPGx itself states for the "
                "annotation."
            ),
            null_meaning=(
                "ClinPGx states no phenotype text for the annotation."
            ),
        ),
        meaning=Omitted,
    )
    phenotypeFromSourceId: Field[str] = field(
        name="phenotypeFromSourceId",
        definition=FieldDefinition(
            value=(
                "The phenotype identifier ClinPGx itself states for the "
                "annotation."
            ),
            null_meaning=(
                "ClinPGx states no phenotype identifier for the "
                "annotation."
            ),
        ),
        meaning=Omitted,
    )
    genotypeId: Field[str] = field(
        name="genotypeId",
        definition=FieldDefinition(
            value=(
                "The genotype identifier the file states for the "
                "annotation, in 'chromosome position reference "
                "alternate[,alternate]' form."
            ),
            null_meaning=(
                "The file states no genotype identifier for the annotation."
            ),
        ),
        meaning=Omitted,
    )
    haplotypeId: Field[str] = field(
        name="haplotypeId",
        definition=FieldDefinition(
            value=(
                "The haplotype identifier the file states for the "
                "annotation, when the annotation is haplotype-level."
            ),
            null_meaning="The file states no haplotype identifier.",
        ),
        meaning=Omitted,
    )
    haplotypeFromSourceId: Field[str] = field(
        name="haplotypeFromSourceId",
        definition=FieldDefinition(
            value=(
                "The source haplotype identifier the file states for the "
                "annotation, when the annotation is haplotype-level."
            ),
            null_meaning=(
                "The file states no source haplotype identifier."
            ),
        ),
        meaning=Omitted,
    )
    variantRsId: Field[str] = field(
        name="variantRsId",
        definition=FieldDefinition(
            value=(
                "The dbSNP rs identifier the file states for the "
                "annotation's variant."
            ),
            null_meaning="The file states no rs identifier.",
        ),
        meaning=Omitted,
    )
    variantFunctionalConsequenceId: Field[str] = field(
        name="variantFunctionalConsequenceId",
        definition=FieldDefinition(
            value=(
                "The sequence-ontology consequence identifier the file "
                "states for the annotation's variant."
            ),
            null_meaning=(
                "The file states no functional-consequence identifier."
            ),
        ),
        meaning=Omitted,
    )
    targetFromSourceId: Field[str] = field(
        name="targetFromSourceId",
        definition=FieldDefinition(
            value=(
                "The target identifier the file states for the annotation, "
                "as an Ensembl gene identifier where the file states one."
            ),
            null_meaning="The file states no target identifier.",
        ),
        meaning=Omitted,
    )
    directionality: Field[str] = field(
        name="directionality",
        definition=FieldDefinition(
            value=(
                "The directionality label the file states for the "
                "annotation, when it states one."
            ),
            null_meaning="The file states no directionality label.",
        ),
        meaning=Omitted,
    )
