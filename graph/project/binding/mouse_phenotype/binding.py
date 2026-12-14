"""Bind the mouse-model observations to the mouse-phenotype record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.mouse_phenotype.node import MousePhenotypeNode
from project.relation.source.impc_mouse_model_observations import (
    ImpcMouseModelObservations,
)


mouse_phenotype_binding = node_binding(
    target=MousePhenotypeNode,
    rows=ImpcMouseModelObservations.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.model_id.alter_rows().drop_null(),
        properties=MousePhenotypeNode(),
    ),
    name="impc_mouse_model_phenotypes",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The impc_mouse_model_observations relation fulfils the "
                "mouse-phenotype use as the platform's phenotype evidence "
                "entry: each row the pinned IMPC file states supplies one "
                "record, keyed by the model accession the file states, "
                "covering every mouse-model annotation the file states; a "
                "row without a model accession supplies no record.",
                limitations=(
                    Limitation(
                        "The record set states no per-phenotype grain, no "
                        "human-target resolution and no literature "
                        "reference: the published mouse-phenotype dataset "
                        "groups annotations to (mouse gene, human target, "
                        "MP term) through a three-hop inner join whose "
                        "unmapped rows it drops silently, and cites "
                        "PMIDs duplicated across a model's phenotype "
                        "rows; this slice re-derives neither, and its "
                        "67,242 model-grain records are not a count the "
                        "published dataset's finer grain matches."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One mouse-model observation row produces one "
                    "mouse-phenotype record.",
                ),
            ),
        ),
    ),
)