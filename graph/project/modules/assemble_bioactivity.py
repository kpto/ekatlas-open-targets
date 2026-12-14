"""Assemble the release's ChEMBL bioactivity rows as declared steps.

The operations compose the release's bioactivity dataset:

* ``flatten_component_genes`` states the pinned dump's component rows flat —
  the target, its component, the accession ChEMBL states for the component
  and the gene of the platform's universe the accession resolves to (null
  where it resolves to none);
* ``flatten_site_pairs`` states the binding-site component pairs flat — the
  target and the component of every site-component link;
* ``credit_target_genes`` states the release's credit rule: a target credits
  the genes of its binding-site components where a site is recorded on one of
  its mapped components, and every mapped gene otherwise; a target with no
  mapped component credits none, and the complex flag marks the targets that
  credit more than one gene;
* ``flatten_activities`` states the activity rows flat — every activity
  joined to its assay and its target dictionary row, with the columns the
  release's funnel reads;
* ``flatten_credited_activities`` states the funnel rows flat — the activity
  columns with the credited gene, the complex flag and the molecule and drug
  accessions;
* ``flatten_annotated_activities`` states the annotated rows flat — with the
  document columns and the variant mutation;
* ``assemble_bioactivity`` applies the release's funnel and value mappings in
  one declared step: the seven prefilters and the degradation exclusion (the
  funnel, in the release's order), the measurement class from the standard
  type, the depositor's outcome from the lowercased comment, and the
  placeholder mutation as the absence of a mutation.

The flatten operations are mechanics: they restate one joined row as one
flat row and change nothing else. The credit and assemble operations carry
the release's declared policy; their SQL states it as the release states it.
"""

from collections.abc import Sequence

from ekatlas import (
    Nullable,
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class ComponentGene(Shape):
    tid: Selection[int]
    component_id: Selection[int]
    accession: Selection[str]
    gene: Selection[Nullable[str]]


class SitePair(Shape):
    tid: Selection[int]
    component_id: Selection[int]


class CreditedTarget(Shape):
    tid: Selection[int]
    gene: Selection[str]
    complex_flag: Selection[bool]


class ActivityContext(Shape):
    activity_id: Selection[int]
    assay_id: Selection[int]
    molregno: Selection[int]
    doc_id: Selection[Nullable[int]]
    standard_type: Selection[Nullable[str]]
    standard_value: Selection[Nullable[float]]
    standard_units: Selection[Nullable[str]]
    standard_text_value: Selection[Nullable[str]]
    pchembl_value: Selection[Nullable[float]]
    activity_comment: Selection[Nullable[str]]
    action_type: Selection[Nullable[str]]
    modality: Selection[Nullable[str]]
    potential_duplicate: Selection[Nullable[int]]
    assay_chembl_id: Selection[str]
    assay_type: Selection[Nullable[str]]
    assay_description: Selection[Nullable[str]]
    assay_organism: Selection[Nullable[str]]
    confidence_score: Selection[Nullable[int]]
    variant_id: Selection[Nullable[int]]
    target_chembl_id: Selection[Nullable[str]]
    target_type: Selection[Nullable[str]]
    tax_id: Selection[Nullable[int]]
    tid: Selection[Nullable[int]]


class CreditedActivity(Shape):
    activity_id: Selection[int]
    assay_id: Selection[int]
    molregno: Selection[int]
    doc_id: Selection[Nullable[int]]
    standard_type: Selection[Nullable[str]]
    standard_value: Selection[Nullable[float]]
    standard_units: Selection[Nullable[str]]
    standard_text_value: Selection[Nullable[str]]
    pchembl_value: Selection[Nullable[float]]
    activity_comment: Selection[Nullable[str]]
    action_type: Selection[Nullable[str]]
    modality: Selection[Nullable[str]]
    potential_duplicate: Selection[Nullable[int]]
    assay_chembl_id: Selection[str]
    assay_type: Selection[Nullable[str]]
    assay_description: Selection[Nullable[str]]
    assay_organism: Selection[Nullable[str]]
    confidence_score: Selection[Nullable[int]]
    variant_id: Selection[Nullable[int]]
    target_chembl_id: Selection[Nullable[str]]
    target_type: Selection[Nullable[str]]
    tax_id: Selection[Nullable[int]]
    gene: Selection[str]
    complex_flag: Selection[bool]
    drug_from_source: Selection[Nullable[str]]
    drug_id: Selection[Nullable[str]]


class AnnotatedActivity(Shape):
    activity_id: Selection[int]
    assay_id: Selection[int]
    doc_id: Selection[Nullable[int]]
    standard_type: Selection[Nullable[str]]
    standard_value: Selection[Nullable[float]]
    standard_units: Selection[Nullable[str]]
    standard_text_value: Selection[Nullable[str]]
    pchembl_value: Selection[Nullable[float]]
    activity_comment: Selection[Nullable[str]]
    action_type: Selection[Nullable[str]]
    modality: Selection[Nullable[str]]
    potential_duplicate: Selection[Nullable[int]]
    assay_chembl_id: Selection[str]
    assay_type: Selection[Nullable[str]]
    assay_description: Selection[Nullable[str]]
    assay_organism: Selection[Nullable[str]]
    confidence_score: Selection[Nullable[int]]
    variant_id: Selection[Nullable[int]]
    target_chembl_id: Selection[Nullable[str]]
    target_type: Selection[Nullable[str]]
    tax_id: Selection[Nullable[int]]
    complex_flag: Selection[bool]
    drug_from_source: Selection[Nullable[str]]
    drug_id: Selection[Nullable[str]]
    gene: Selection[str]
    document_id: Selection[Nullable[str]]
    doc_type: Selection[Nullable[str]]
    pubmed_id: Selection[Nullable[int]]
    year: Selection[Nullable[int]]
    variant_mutation: Selection[Nullable[str]]


class BioactivityRow(Shape):
    activity_id: Selection[int]
    target_id: Selection[str]
    drug_from_source_id: Selection[Nullable[str]]
    drug_id: Selection[Nullable[str]]
    pchembl_value: Selection[float]
    standard_measurement_type: Selection[Nullable[str]]
    standard_measurement_value: Selection[Nullable[float]]
    measurement_class: Selection[str]
    activity_outcome: Selection[Nullable[str]]
    assay_action_type: Selection[Nullable[str]]
    le: Selection[Nullable[float]]
    lle: Selection[Nullable[float]]
    assay_id: Selection[str]
    assay_type: Selection[Nullable[str]]
    assay_description: Selection[Nullable[str]]
    assay_organism: Selection[Nullable[str]]
    confidence_score: Selection[Nullable[int]]
    variant_from_source: Selection[Nullable[str]]
    target_from_source_id: Selection[Nullable[str]]
    complex_flag: Selection[bool]
    document_id: Selection[Nullable[str]]
    doc_type: Selection[Nullable[str]]
    pubmed_id: Selection[Nullable[int]]
    year: Selection[Nullable[int]]


FLATTEN_COMPONENT_GENES = RelationOperationSpec(
    name="flatten_component_genes",
    output=ComponentGene,
    grain="one_per_input_row",
)

flatten_component_genes = RelationOperation(FLATTEN_COMPONENT_GENES)

FLATTEN_SITE_PAIRS = RelationOperationSpec(
    name="flatten_site_pairs",
    output=SitePair,
    grain="one_per_input_row",
)

flatten_site_pairs = RelationOperation(FLATTEN_SITE_PAIRS)

CREDIT_TARGET_GENES = RelationOperationSpec(
    name="credit_target_genes",
    output=CreditedTarget,
    grain="one_per_group",
)

credit_target_genes = RelationOperation(CREDIT_TARGET_GENES)

FLATTEN_ACTIVITIES = RelationOperationSpec(
    name="flatten_activities",
    output=ActivityContext,
    grain="one_per_input_row",
)

flatten_activities = RelationOperation(FLATTEN_ACTIVITIES)

FLATTEN_CREDITED_ACTIVITIES = RelationOperationSpec(
    name="flatten_credited_activities",
    output=CreditedActivity,
    grain="one_per_input_row",
)

flatten_credited_activities = RelationOperation(
    FLATTEN_CREDITED_ACTIVITIES
)

FLATTEN_ANNOTATED_ACTIVITIES = RelationOperationSpec(
    name="flatten_annotated_activities",
    output=AnnotatedActivity,
    grain="one_per_input_row",
)

flatten_annotated_activities = RelationOperation(
    FLATTEN_ANNOTATED_ACTIVITIES
)

ASSEMBLE_BIOACTIVITY = RelationOperationSpec(
    name="assemble_bioactivity",
    output=BioactivityRow,
    grain="one_per_input_row",
)

assemble_bioactivity = RelationOperation(ASSEMBLE_BIOACTIVITY)


class FlattenComponentGenesEmitter:
    """State the component rows flat."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left"."left".tid AS tid,
    "left"."left".component_id AS component_id,
    "left"."right".accession AS accession,
    "right".gene AS gene
FROM {relation}
"""


class FlattenSitePairsEmitter:
    """State the binding-site component pairs flat."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left".tid AS tid,
    "right".component_id AS component_id
FROM {relation}
"""


class CreditTargetGenesEmitter:
    """State the release's credit rule over the component rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH mapped AS (
    SELECT
        "left".tid AS tid,
        "left".component_id AS component_id,
        "left".gene AS gene,
        MAX(CASE
            WHEN "right".tid = "left".tid
             AND "right".component_id = "left".component_id
            THEN 1 ELSE 0 END) AS in_site
    FROM {relation}
    WHERE "left".gene IS NOT NULL
    GROUP BY
        "left".tid, "left".component_id, "left".gene
),
any_site AS (
    SELECT tid, bool_or(in_site = 1) AS has_site
    FROM mapped
    GROUP BY tid
),
credited AS (
    SELECT m.tid AS tid, m.gene AS gene
    FROM mapped m
    JOIN any_site a ON m.tid = a.tid
    WHERE a.has_site = false OR m.in_site = 1
    GROUP BY m.tid, m.gene
)
SELECT
    tid,
    gene,
    count(*) OVER (PARTITION BY tid) > 1 AS complex_flag
FROM credited
"""


class FlattenActivitiesEmitter:
    """State the activity rows flat."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left"."left".activity_id AS activity_id,
    "left"."left".assay_id AS assay_id,
    "left"."left".molregno AS molregno,
    "left"."left".doc_id AS doc_id,
    "left"."left".standard_type AS standard_type,
    "left"."left".standard_value AS standard_value,
    "left"."left".standard_units AS standard_units,
    "left"."left".standard_text_value AS standard_text_value,
    "left"."left".pchembl_value AS pchembl_value,
    "left"."left".activity_comment AS activity_comment,
    "left"."left".action_type AS action_type,
    "left"."left".modality AS modality,
    "left"."left".potential_duplicate AS potential_duplicate,
    "left"."right".chembl_id AS assay_chembl_id,
    "left"."right".assay_type AS assay_type,
    "left"."right".description AS assay_description,
    "left"."right".assay_organism AS assay_organism,
    "left"."right".confidence_score AS confidence_score,
    "left"."right".variant_id AS variant_id,
    "right".chembl_id AS target_chembl_id,
    "right".target_type AS target_type,
    "right".tax_id AS tax_id,
    "left"."right".tid AS tid
FROM {relation}
"""


class FlattenCreditedActivitiesEmitter:
    """State the funnel rows flat."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left"."left"."left".activity_id AS activity_id,
    "left"."left"."left".assay_id AS assay_id,
    "left"."left"."left".molregno AS molregno,
    "left"."left"."left".doc_id AS doc_id,
    "left"."left"."left".standard_type AS standard_type,
    "left"."left"."left".standard_value AS standard_value,
    "left"."left"."left".standard_units AS standard_units,
    "left"."left"."left".standard_text_value AS standard_text_value,
    "left"."left"."left".pchembl_value AS pchembl_value,
    "left"."left"."left".activity_comment AS activity_comment,
    "left"."left"."left".action_type AS action_type,
    "left"."left"."left".modality AS modality,
    "left"."left"."left".potential_duplicate AS potential_duplicate,
    "left"."left"."left".assay_chembl_id AS assay_chembl_id,
    "left"."left"."left".assay_type AS assay_type,
    "left"."left"."left".assay_description AS assay_description,
    "left"."left"."left".assay_organism AS assay_organism,
    "left"."left"."left".confidence_score AS confidence_score,
    "left"."left"."left".variant_id AS variant_id,
    "left"."left"."left".target_chembl_id AS target_chembl_id,
    "left"."left"."left".target_type AS target_type,
    "left"."left"."left".tax_id AS tax_id,
    "left"."left"."right".gene AS gene,
    "left"."left"."right".complex_flag AS complex_flag,
    "left"."right".chembl_id AS drug_from_source,
    "right".molecule_id AS drug_id
FROM {relation}
"""


class FlattenAnnotatedActivitiesEmitter:
    """State the annotated rows flat."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left"."left".activity_id AS activity_id,
    "left"."left".assay_id AS assay_id,
    "left"."left".doc_id AS doc_id,
    "left"."left".standard_type AS standard_type,
    "left"."left".standard_value AS standard_value,
    "left"."left".standard_units AS standard_units,
    "left"."left".standard_text_value AS standard_text_value,
    "left"."left".pchembl_value AS pchembl_value,
    "left"."left".activity_comment AS activity_comment,
    "left"."left".action_type AS action_type,
    "left"."left".modality AS modality,
    "left"."left".potential_duplicate AS potential_duplicate,
    "left"."left".assay_chembl_id AS assay_chembl_id,
    "left"."left".assay_type AS assay_type,
    "left"."left".assay_description AS assay_description,
    "left"."left".assay_organism AS assay_organism,
    "left"."left".confidence_score AS confidence_score,
    "left"."left".variant_id AS variant_id,
    "left"."left".target_chembl_id AS target_chembl_id,
    "left"."left".target_type AS target_type,
    "left"."left".tax_id AS tax_id,
    "left"."left".complex_flag AS complex_flag,
    "left"."left".drug_from_source AS drug_from_source,
    "left"."left".drug_id AS drug_id,
    "left"."left".gene AS gene,
    "left"."right".chembl_id AS document_id,
    "left"."right".doc_type AS doc_type,
    "left"."right".pubmed_id AS pubmed_id,
    "left"."right".year AS year,
    "right".mutation AS variant_mutation
FROM {relation}
"""


class AssembleBioactivityEmitter:
    """Apply the release's funnel and value mappings to the activity rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left".activity_id AS activity_id,
    "left".gene AS target_id,
    "left".drug_from_source AS drug_from_source_id,
    "left".drug_id AS drug_id,
    "left".pchembl_value AS pchembl_value,
    "left".standard_type AS standard_measurement_type,
    "left".standard_value AS standard_measurement_value,
    CASE "left".standard_type
        WHEN 'Ki' THEN 'affinity'
        WHEN 'Kd' THEN 'affinity'
        WHEN 'IC50' THEN 'inhibition'
        WHEN 'EC50' THEN 'functional_potency'
        WHEN 'AC50' THEN 'functional_potency'
        WHEN 'XC50' THEN 'functional_potency'
        WHEN 'Potency' THEN 'functional_potency'
        WHEN 'ED50' THEN 'functional_potency'
    END AS measurement_class,
    CASE lower(trim("left".activity_comment))
        WHEN 'active' THEN 'active'
        WHEN 'not active' THEN 'inactive'
        WHEN 'inactive' THEN 'inactive'
        WHEN 'inconclusive' THEN 'inconclusive'
    END AS activity_outcome,
    "left".action_type AS assay_action_type,
    "right".le AS le,
    "right".lle AS lle,
    "left".assay_chembl_id AS assay_id,
    "left".assay_type AS assay_type,
    "left".assay_description AS assay_description,
    "left".assay_organism AS assay_organism,
    "left".confidence_score AS confidence_score,
    CASE WHEN "left".variant_mutation = 'UNDEFINED MUTATION'
         THEN NULL ELSE "left".variant_mutation END AS variant_from_source,
    "left".target_chembl_id AS target_from_source_id,
    "left".complex_flag AS complex_flag,
    "left".document_id AS document_id,
    "left".doc_type AS doc_type,
    "left".pubmed_id AS pubmed_id,
    "left".year AS year
FROM {relation}
WHERE "left".modality IS DISTINCT FROM 'Targeted Protein Degradation'
  AND "left".tax_id = 9606
  AND "left".potential_duplicate IS DISTINCT FROM 1
  AND "left".target_type LIKE '%PROTEIN%'
  AND ("left".standard_value IS NOT NULL
       OR "left".standard_text_value IS NOT NULL
       OR "left".activity_comment IS NOT NULL
       OR "left".pchembl_value IS NOT NULL)
  AND "left".assay_type IS NOT NULL
  AND "left".assay_type NOT IN ('A', 'T', 'P')
  AND "left".pchembl_value IS NOT NULL
"""


__all__ = [
    "ASSEMBLE_BIOACTIVITY",
    "CREDIT_TARGET_GENES",
    "FLATTEN_ACTIVITIES",
    "FLATTEN_ANNOTATED_ACTIVITIES",
    "FLATTEN_COMPONENT_GENES",
    "FLATTEN_CREDITED_ACTIVITIES",
    "FLATTEN_SITE_PAIRS",
    "ActivityContext",
    "AnnotatedActivity",
    "AssembleBioactivityEmitter",
    "BioactivityRow",
    "CreditTargetGenesEmitter",
    "CreditedActivity",
    "CreditedTarget",
    "ComponentGene",
    "FlattenActivitiesEmitter",
    "FlattenAnnotatedActivitiesEmitter",
    "FlattenComponentGenesEmitter",
    "FlattenCreditedActivitiesEmitter",
    "FlattenSitePairsEmitter",
    "SitePair",
    "assemble_bioactivity",
    "credit_target_genes",
    "flatten_activities",
    "flatten_annotated_activities",
    "flatten_component_genes",
    "flatten_credited_activities",
    "flatten_site_pairs",
]
