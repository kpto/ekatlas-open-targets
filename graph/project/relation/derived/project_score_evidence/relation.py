"""The pinned ProjectScore file's disease associations, keyed by a declared composition."""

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

from project.relation.source.project_score_mapped_diseases import (
    ProjectScoreMappedDiseaseRows,
)

rows = ProjectScoreMappedDiseaseRows.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class ProjectScoreEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="project_score_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per disease-association entry the pinned "
                    "ProjectScore file states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned ProjectScore file's CRISPR-screen "
                    "disease associations: every cancer type, gene and "
                    "disease association the file states, with the priority "
                    "score the file gives the association and the "
                    "pre-mapped identifiers the file arrives carrying.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the gene symbol and the EFO disease identifier "
                            "joined by a vertical bar — declared here, not "
                            "an accession the source states."
                        ),
                        Limitation(
                            "The target and disease identities arrive "
                            "pre-mapped: the Ensembl and EFO identifiers are "
                            "the upstream ProjectScore pipeline's resolution, "
                            "which the pinned inputs do not document; no "
                            "mapping is performed here."
                        ),
                        Limitation(
                            "The priority score is the file's own, on its own "
                            "scale (measured 36.0 to 83.8): the published "
                            "dataset rescales it with a documented floor and "
                            "clamp this relation does not restate, and "
                            "declares no rescaled score here."
                        ),
                        Limitation(
                            "The file states no per-association literature: "
                            "the published dataset attaches one constant "
                            "publication to every row; this relation "
                            "supplies none."
                        ),
                        Limitation(
                            "The file states no direction of effect, on the "
                            "trait or on the target: nothing here supplies "
                            "one."
                        ),
                        Limitation(
                            "The file states no pancancer rows; the published "
                            "dataset's pancancer exclusion therefore has "
                            "nothing to exclude here, and no scope policy is "
                            "applied."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene-disease association stated for "
                        "one cancer type; no two rows share the gene symbol "
                        "and disease identifier composition."
                    ),
                    Claim(
                        "Every stated row carries the gene symbol, the EFO "
                        "disease identifier, the Ensembl gene identifier and "
                        "the priority score."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.target_symbol.apply(
            concat,
            value_expression("|"),
            rows.shape.disease_id,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the gene symbol and the EFO disease "
            "identifier joined by a vertical bar.",
        ),
        meaning=Omitted,
    )
    cancer_type = computed_field(
        rows.shape.cancer_type,
        definition=FieldDefinition(
            "The cancer type the file states for the association, in the "
            "file's own dotted text.",
        ),
        meaning=Omitted,
    )
    target_symbol = computed_field(
        rows.shape.target_symbol,
        definition=FieldDefinition(
            "The gene symbol the file states for the association.",
        ),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.disease_name,
        definition=FieldDefinition(
            "The disease name the file states for the association.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition(
            "The EFO disease identifier the file states for the association.",
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        rows.shape.target_id,
        definition=FieldDefinition(
            "The Ensembl gene identifier the file states for the association.",
        ),
        meaning=Omitted,
    )
    priority = computed_field(
        rows.shape.priority,
        definition=FieldDefinition(
            "The priority score the file states for the association, on the "
            "file's own scale.",
        ),
        meaning=Omitted,
    )