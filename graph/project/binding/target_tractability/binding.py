"""Bind the tractability bucket assessments to the target record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.target_tractability.node import TargetTractabilityNode
from project.relation.derived.tractability_bucket_assessment.relation import (
    TractabilityBucketAssessment,
)


tractability_binding = node_binding(
    target=TargetTractabilityNode,
    rows=TractabilityBucketAssessment.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.assessment_key,
        properties=TargetTractabilityNode(
            bucket_member=row.value,
        ),
    ),
    name="tractability_bucket_assessments",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The tractability_bucket_assessment relation fulfils the "
                "target-tractability use as the platform's bucket-assessment "
                "entry: each gene-modality-category assessment the relation "
                "states for a gene of the platform's universe supplies one "
                "record keyed by the gene-modality-category composition the "
                "relation declares, carrying whether the pinned file states "
                "membership. The relation covers every bucket the file "
                "states for the 18,869 universe genes: 528,332 records, the "
                "count the published reference table carries.",
            ),
            claims=(
                Claim(
                    "One tractability record is produced per stated bucket "
                    "assessment.",
                ),
            ),
        ),
    ),
)
