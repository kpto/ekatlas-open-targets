"""The pinned cancer biomarker file's associations, keyed by a declared composition."""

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

from project.relation.source.cancer_biomarker_associations import (
    CancerBiomarkerAssociationRows,
)

rows = CancerBiomarkerAssociationRows.row_source().distinct()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class CancerBiomarkerEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="cancer_biomarker_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct biomarker association the pinned "
                    "file states, each association once"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned cancer biomarker file's associations: "
                    "every biomarker, gene, tumour type, drug, alteration "
                    "and evidence level the file states, each stated "
                    "association once.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the biomarker name, gene symbol, primary tumour "
                            "type, drug and alteration joined by vertical "
                            "bars — declared here, not an accession the "
                            "source states."
                        ),
                        Limitation(
                            "Measured on the distinct rows, the composition "
                            "names 981 of the 1,441: 460 rows share a "
                            "composition with another row and the file states "
                            "no tie-breaker; the key does not name every "
                            "stated association individually."
                        ),
                        Limitation(
                            "The file repeats rows verbatim: its 1,442 rows "
                            "state 1,441 distinct rows, and this relation "
                            "states each distinct association once."
                        ),
                        Limitation(
                            "The drug and tumour-type columns are the file's "
                            "own JSON-ish text: the published dataset splits "
                            "them, pairs alteration types cyclically when "
                            "fewer types than alterations are stated and "
                            "overrides legacy gene symbols; this relation "
                            "splits, pairs and rewrites none."
                        ),
                        Limitation(
                            "The file states no score: the published dataset "
                            "assigns every row a constant score; this "
                            "relation declares none, and the evidence-level "
                            "column stays the file's own text."
                        ),
                        Limitation(
                            "The file states no direction of effect and no "
                            "resolved target or disease identity: the "
                            "published dataset resolves tumour types to "
                            "disease identifiers by normalising names "
                            "against a reference file; no resolution is "
                            "performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one distinct biomarker association the "
                        "pinned file states for a biomarker, a gene, a tumour "
                        "type, a drug and an alteration."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.biomarker.apply(
            concat,
            value_expression("|"),
            rows.shape.gene,
            value_expression("|"),
            rows.shape.primary_tumor_type_full_name,
            value_expression("|"),
            rows.shape.drug,
            value_expression("|"),
            rows.shape.alteration,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the biomarker name, gene symbol, "
            "primary tumour type, drug and alteration joined by vertical "
            "bars.",
        ),
        meaning=Omitted,
    )
    alteration = computed_field(
        rows.shape.alteration,
        definition=FieldDefinition(
            "The alteration the file states for the association, as the "
            "file's own text.",
        ),
        meaning=Omitted,
    )
    alteration_type = computed_field(
        rows.shape.alteration_type,
        definition=FieldDefinition(
            "The alteration type the file states for the association.",
        ),
        meaning=Omitted,
    )
    assay_type = computed_field(
        rows.shape.assay_type,
        definition=FieldDefinition(
            "The assay type the file states for the association.",
        ),
        meaning=Omitted,
    )
    association = computed_field(
        rows.shape.association,
        definition=FieldDefinition(
            "The association category the file states for the association, "
            "in the file's own vocabulary.",
        ),
        meaning=Omitted,
    )
    biomarker = computed_field(
        rows.shape.biomarker,
        definition=FieldDefinition(
            "The biomarker name the file states for the association.",
        ),
        meaning=Omitted,
    )
    comments = computed_field(
        rows.shape.comments,
        definition=FieldDefinition(
            "The comments the file states for the association.",
        ),
        meaning=Omitted,
    )
    curation_date = computed_field(
        rows.shape.curation_date,
        definition=FieldDefinition(
            "The curation date the file states for the association, as the "
            "file's own text.",
        ),
        meaning=Omitted,
    )
    curator = computed_field(
        rows.shape.curator,
        definition=FieldDefinition(
            "The curators the file states for the association.",
        ),
        meaning=Omitted,
    )
    drug = computed_field(
        rows.shape.drug,
        definition=FieldDefinition(
            "The drug the file states for the association, as the file's own "
            "JSON-ish text.",
        ),
        meaning=Omitted,
    )
    drug_full_name = computed_field(
        rows.shape.drug_full_name,
        definition=FieldDefinition(
            "The drug's full name the file states for the association, as "
            "the file's own JSON-ish text.",
        ),
        meaning=Omitted,
    )
    drug_status = computed_field(
        rows.shape.drug_status,
        definition=FieldDefinition(
            "The drug status the file states for the association.",
        ),
        meaning=Omitted,
    )
    evidence_level = computed_field(
        rows.shape.evidence_level,
        definition=FieldDefinition(
            "The evidence level the file states for the association, in the "
            "file's own vocabulary.",
        ),
        meaning=Omitted,
    )
    gene = computed_field(
        rows.shape.gene,
        definition=FieldDefinition(
            "The gene symbol the file states for the association; the file's "
            "own spelling, with any legacy symbol it uses.",
        ),
        meaning=Omitted,
    )
    metastatic_tumor_type = computed_field(
        rows.shape.metastatic_tumor_type,
        definition=FieldDefinition(
            "The metastatic tumour type the file states for the association.",
        ),
        meaning=Omitted,
    )
    primary_tumor_acronym = computed_field(
        rows.shape.primary_tumor_acronym,
        definition=FieldDefinition(
            "The primary tumour type acronym the file states.",
        ),
        meaning=Omitted,
    )
    primary_tumor_type_full_name = computed_field(
        rows.shape.primary_tumor_type_full_name,
        definition=FieldDefinition(
            "The primary tumour type the file states for the association.",
        ),
        meaning=Omitted,
    )
    source = computed_field(
        rows.shape.source,
        definition=FieldDefinition(
            "The source the file cites for the association, as the file's "
            "own text.",
        ),
        meaning=Omitted,
    )
    targeting = computed_field(
        rows.shape.targeting,
        definition=FieldDefinition(
            "The targeting the file states for the association.",
        ),
        meaning=Omitted,
    )
    transcript = computed_field(
        rows.shape.transcript,
        definition=FieldDefinition(
            "The transcript the file states for the association.",
        ),
        meaning=Omitted,
    )