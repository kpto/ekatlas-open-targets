"""The ClinPGx drug-response annotations with their drug names resolved against the pinned molecule index."""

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
    Selection,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions import Operation

from project.expression.lower_text import lower_text
from project.modules.greatest_accession_by_name import greatest_accession_by_name
from project.relation.derived.curated_phenotype_annotations.relation import (
    CuratedPhenotypeAnnotations,
)
from project.relation.source.chembl_molecule_names import ChemblMoleculeNames

name_rows = ChemblMoleculeNames.row_source().custom_op(
    greatest_accession_by_name,
)

resolution_rows = CuratedPhenotypeAnnotations.row_source().join(
    name_rows,
    on=lambda annotation, names: (
        lower_text(annotation.drug_name),
        names.drug_name,
    ),
    how="left",
).distinct()

concat_key: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


class ClinpgxDrugResolutions(DerivedRelation(resolution_rows)):
    options = DerivedRelationOptions(
        name="clinpgx_drug_resolutions",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per ClinPGx annotation, drug-name mention, "
                    "curated reading and resolved accession"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the release's drug-response annotations with "
                    "drug identity resolved: every ClinPGx genotype "
                    "annotation, drug mention and curated phenotype "
                    "reading, each with the CHEMBL accession the pinned "
                    "molecule index carries under that name where it "
                    "carries one.",
                    limitations=(
                        Limitation(
                            "The accession is a name-based resolution "
                            "re-declared here, not an identity the source "
                            "states: an exact match, case-folded, between "
                            "the mention's name and the pinned molecule "
                            "intermediate's preferred name — the index's "
                            "synonyms and trade names are not read — and "
                            "where several molecules carry one name, the "
                            "greatest accession wins, without a confidence "
                            "field."
                        ),
                        Limitation(
                            "4,879 of the stated drug mentions name no "
                            "molecule the pinned intermediate states under "
                            "that name; they carry no accession here, as "
                            "the release publishes them with a null "
                            "accession rather than dropping them."
                        ),
                        Limitation(
                            "The release flags each drug as acting "
                            "directly on the annotation's target by "
                            "joining the drug's published "
                            "mechanism-of-action targets; that flag is an "
                            "inference over a dataset this graph does not "
                            "re-derive, it is not a ClinPGx statement, "
                            "and no relation here states it."
                        ),
                        Limitation(
                            "The release parses the genotype identifier "
                            "into platform variant identities per "
                            "alternate allele and multiplies rows "
                            "accordingly; this relation keeps the "
                            "genotype identifier as the source states it "
                            "and resolves no variant identity."
                        ),
                        Limitation(
                            "The curated reading is the hand-maintained "
                            "lookup's claim and the release's "
                            "phenotype-text replacement is policy; both "
                            "are stated by the curated-annotation relation "
                            "this relation reads, not re-derived here."
                        ),
                        Limitation(
                            "The source states no row identifier: the "
                            "evidence key is the declared composition of "
                            "every field this relation states — the "
                            "annotation's statement key and the resolved "
                            "accession included — a change to any part "
                            "names a different statement; parts the "
                            "source leaves unstated enter the composition "
                            "as empty text."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one annotation × drug mention × "
                        "curated reading; no two rows share the "
                        "evidence-key composition."
                    ),
                    Claim(
                        "Every row states its drug by the name ClinPGx "
                        "gives it; the accession is stated where the "
                        "pinned molecule index carries that name."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        concat_key(
            resolution_rows.shape.left.extract(
                lambda annotation: annotation.evidence_key,
            ),
            value_expression("|"),
            resolution_rows.shape.left.extract(
                lambda annotation: annotation.drug_name,
            ).default_to(""),
            value_expression("|"),
            resolution_rows.shape.right.extract(
                lambda names: names.accession,
            ).default_to(""),
        ),
        definition=FieldDefinition(
            "The declared evidence key: the annotation's statement key, "
            "the drug name and the resolved accession joined by vertical "
            "bars.",
        ),
        meaning=Omitted,
    )
    statement_key = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.evidence_key,
        ),
        definition=FieldDefinition(
            "The evidence key the curated-annotation relation declares "
            "for this row's annotation reading.",
        ),
        meaning=Omitted,
    )
    study_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.study_id,
        ),
        definition=FieldDefinition(
            "The study identifier the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    evidence_level = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.evidence_level,
        ),
        definition=FieldDefinition(
            "The evidence-level label the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.literature,
        ),
        definition=FieldDefinition(
            "The literature identifiers the file states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    genotype = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.genotype,
        ),
        definition=FieldDefinition(
            "The genotype the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    genotype_annotation_text = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.genotype_annotation_text,
        ),
        definition=FieldDefinition(
            "The genotype-annotation text the file states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    phenotype_text = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.phenotype_text,
        ),
        definition=FieldDefinition(
            "The phenotype text ClinPGx itself states for the annotation.",
        ),
        meaning=Omitted,
    )
    phenotype_from_source_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.phenotype_from_source_id,
        ),
        definition=FieldDefinition(
            "The phenotype identifier ClinPGx itself states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    drug_name = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.drug_name,
        ),
        definition=FieldDefinition(
            "The drug name ClinPGx states for the mention.",
        ),
        meaning=Omitted,
    )
    curated_phenotype = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.curated_phenotype,
        ),
        definition=FieldDefinition(
            "The curated phenotype reading the lookup states for the "
            "annotation text; absent where the lookup states no reading "
            "for it.",
        ),
        meaning=Omitted,
    )
    pgx_category = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.pgx_category,
        ),
        definition=FieldDefinition(
            "The pharmacogenomic-category label the file states for the "
            "annotation.",
        ),
        meaning=Omitted,
    )
    genotype_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.genotype_id,
        ),
        definition=FieldDefinition(
            "The genotype identifier the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    haplotype_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.haplotype_id,
        ),
        definition=FieldDefinition(
            "The haplotype identifier the file states for the annotation, "
            "when it states one.",
        ),
        meaning=Omitted,
    )
    haplotype_from_source_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.haplotype_from_source_id,
        ),
        definition=FieldDefinition(
            "The source haplotype identifier the file states for the "
            "annotation, when it states one.",
        ),
        meaning=Omitted,
    )
    variant_rs_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.variant_rs_id,
        ),
        definition=FieldDefinition(
            "The dbSNP rs identifier the file states for the annotation's "
            "variant.",
        ),
        meaning=Omitted,
    )
    variant_functional_consequence_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: (
                annotation.variant_functional_consequence_id
            ),
        ),
        definition=FieldDefinition(
            "The sequence-ontology consequence identifier the file states "
            "for the annotation's variant.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.target_from_source_id,
        ),
        definition=FieldDefinition(
            "The target identifier the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    directionality = computed_field(
        resolution_rows.shape.left.extract(
            lambda annotation: annotation.directionality,
        ),
        definition=FieldDefinition(
            "The directionality label the file states for the annotation, "
            "when it states one.",
        ),
        meaning=Omitted,
    )
    drug_accession = computed_field(
        resolution_rows.shape.right.extract(
            lambda names: names.accession,
        ),
        definition=FieldDefinition(
            "The CHEMBL accession the pinned molecule index carries under "
            "the drug name, the greatest where several molecules carry "
            "it; absent where the index carries the name under no "
            "molecule.",
        ),
        meaning=Omitted,
    )
