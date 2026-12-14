"""The pair-link rows and the collection the clinical_indication_pairs composes.

The pinned clinical-report mapping's links carry a study, a drug and a
disease identity plus the source names; the pair aggregation reads one row
per link under the pair-shape column names the collection composes and
states the deduplicated studies per drug-disease pair. The stage is pure
mechanics toward one domain concept: it renames, carries no filter and no
independent caveat.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.modules.collect_pair_studies import collect_pair_studies
from project.relation.source.clinical_report_study_mappings import (
    ClinicalReportStudyMappings,
)

mapping_rows = ClinicalReportStudyMappings.row_source()


class PairLinkRows(Stage(mapping_rows)):
    options = StageOptions(
        name="pair_link_rows",
        definition=Definition(
            grain=(
                "one row per study-drug-disease link the pinned "
                "clinical-report mapping states, under the column names "
                "the pair collection reads"
            ),
            identity=(
                "study_id", "drug_id", "disease_id",
                "drug_from_source", "disease_from_source",
            ),
        ),
    )

    study_id = computed_field(
        mapping_rows.shape.study_id,
        meaning=Omitted,
    )
    drug_id = computed_field(
        mapping_rows.shape.drug_id,
        meaning=Omitted,
    )
    disease_id = computed_field(
        mapping_rows.shape.disease_id,
        meaning=Omitted,
    )
    drug_from_source = computed_field(
        mapping_rows.shape.drug_from_source,
        meaning=Omitted,
    )
    disease_from_source = computed_field(
        mapping_rows.shape.disease_from_source,
        meaning=Omitted,
    )


pair_rows = PairLinkRows.row_source().custom_op(collect_pair_studies)
