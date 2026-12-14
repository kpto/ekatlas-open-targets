"""Bind the two pinned prioritisation inputs to the reference record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.target_prioritisation.node import TargetPrioritisationNode
from project.relation.source.mouse_phenotype_term_scores import (
    MousePhenotypeTermScores,
)
from project.relation.source.uniprot_subcellular_locations import (
    UniprotSubcellularLocations,
)


mouse_phenotype_weight_binding = node_binding(
    target=TargetPrioritisationNode,
    rows=MousePhenotypeTermScores.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.phenotype_term_id.alter_rows().drop_null(),
        properties=TargetPrioritisationNode(),
    ),
    name="mouse_phenotype_term_weights",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The mouse_phenotype_term_scores relation fulfils the "
                "prioritisation use as the platform's weighted "
                "phenotype-term reference: each phenotype term the pinned "
                "file states with its score supplies one reference record "
                "keyed by the term identifier the file states — the weight "
                "the target-prioritisation mouse-phenotype feature reads. "
                "The file states 28 terms; it states no target key, so no "
                "per-target record is derivable, and the published "
                "per-target prioritisation table's 78,733 rows are not "
                "fulfilled here.",
            ),
            claims=(
                Claim(
                    "One weighted-term record is produced per phenotype "
                    "term the file states.",
                ),
            ),
        ),
    ),
)


subcellular_location_binding = node_binding(
    target=TargetPrioritisationNode,
    rows=UniprotSubcellularLocations.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.location_term_id.alter_rows().drop_null(),
        properties=TargetPrioritisationNode(),
    ),
    name="subcellular_location_terms",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_subcellular_locations relation fulfils the "
                "prioritisation use as the platform's location-vocabulary "
                "reference: each subcellular-location term the pinned file "
                "states supplies one reference record keyed by the term "
                "identifier the file states — the vocabulary the "
                "membrane-and-secreted prediction reads. The file states "
                "568 terms; it states no target key, so no per-target "
                "record is derivable, and the published per-target "
                "prioritisation table's 78,733 rows are not fulfilled "
                "here.",
            ),
            claims=(
                Claim(
                    "One location-term record is produced per subcellular "
                    "location term the file states.",
                ),
            ),
        ),
    ),
)
