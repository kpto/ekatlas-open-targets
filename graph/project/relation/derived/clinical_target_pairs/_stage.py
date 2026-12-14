"""The drug-target link rows and the collection clinical_target_pairs composes.

The pinned mechanism candidates state each candidate's drug as an array of
accessions and its target as an array of gene identifiers; the row source
expands one accession and one gene at a time and joins the expanded links to
the pinned clinical-report mapping's study-drug-disease links by drug
accession. The pair collection reads the joined rows directly and states one
row per drug-target pair: the join's fan-out is the collection's grain
change, and the grouping states the deduplicated diseases and studies.
"""

from ekatlas import (
    Array,
    Nullable,
    Selection,
    Shape,
)

from project.modules.collect_target_pair_links import collect_target_pair_links
from project.relation.derived.mechanism_candidates.relation import (
    MechanismCandidates,
)
from project.relation.source.clinical_report_study_mappings import (
    ClinicalReportStudyMappings,
)


class CandidateDrugLinks(Shape):
    evidence_key: Selection[Nullable[str]]
    parent_chembl_id: Selection[Nullable[str]]
    chembl_ids: Selection[str]
    maximum_clinical_stage: Selection[Nullable[str]]
    drug_type: Selection[Nullable[str]]
    target_from_source: Selection[Nullable[str]]
    targets: Selection[Nullable[Array[str]]]
    target_symbols: Selection[Nullable[Array[str]]]
    target_type: Selection[Nullable[str]]
    action_type: Selection[Nullable[str]]
    mechanism_of_action: Selection[Nullable[str]]
    confidence: Selection[Nullable[float]]
    statement_type: Selection[Nullable[str]]
    source_regime: Selection[Nullable[str]]
    doc_ids: Selection[Nullable[Array[str]]]
    quote: Selection[Nullable[str]]
    quote_doc_id: Selection[Nullable[str]]


class CandidateTargetLinks(Shape):
    evidence_key: Selection[Nullable[str]]
    parent_chembl_id: Selection[Nullable[str]]
    chembl_ids: Selection[str]
    maximum_clinical_stage: Selection[Nullable[str]]
    drug_type: Selection[Nullable[str]]
    target_from_source: Selection[Nullable[str]]
    targets: Selection[str]
    target_symbols: Selection[Nullable[Array[str]]]
    target_type: Selection[Nullable[str]]
    action_type: Selection[Nullable[str]]
    mechanism_of_action: Selection[Nullable[str]]
    confidence: Selection[Nullable[float]]
    statement_type: Selection[Nullable[str]]
    source_regime: Selection[Nullable[str]]
    doc_ids: Selection[Nullable[Array[str]]]
    quote: Selection[Nullable[str]]
    quote_doc_id: Selection[Nullable[str]]


drug_link_rows = MechanismCandidates.row_source().unnest(
    lambda candidate: candidate.chembl_ids,
    out=CandidateDrugLinks,
)

target_link_rows = drug_link_rows.unnest(
    lambda candidate: candidate.targets,
    out=CandidateTargetLinks,
)

joined_link_rows = target_link_rows.join(
    ClinicalReportStudyMappings.row_source(),
    on=lambda link, mapping: (
        link.chembl_ids,
        mapping.drug_id.alter_rows().drop_null(),
    ),
    how="inner",
)

pair_rows = joined_link_rows.custom_op(collect_target_pair_links)
