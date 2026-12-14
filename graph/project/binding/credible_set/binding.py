from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.credible_set.node import CredibleSetNode
from project.relation.source.credible_sets import CredibleSets


credible_set_binding = node_binding(
    target=CredibleSetNode,
    rows=CredibleSets.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=CredibleSetNode(),
    ),
    name="validated_credible_set_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The credible_sets relation fulfils the credible-set use "
                "as the platform's record of the pinned validated index: "
                "each stated set supplies one record, keyed by the set's "
                "own stated identifier, covering every set the index "
                "states; a set stated without an identifier supplies no "
                "record, and the pinned index states none without one.",
                limitations=(
                    Limitation(
                        "The published credible-set dataset carries the "
                        "same 5,985,854 rows over an identical identifier "
                        "set; but it states a confidence class on every "
                        "row — four classes over the index's "
                        "fine-mapping methods — while the pinned index "
                        "states null confidence throughout, and it adds a "
                        "replication flag on 4,232,162 rows and a "
                        "trans-QTL flag on 17,665 rows the pinned index "
                        "does not state: annotation this mirror does not "
                        "re-run."
                    ),
                    Limitation(
                        "The study identifier resolves to no study record "
                        "here: the study index the release builds from raw "
                        "fine-mapping inputs absent from this mirror is "
                        "not present, so no record carries a study's "
                        "diseases or publications."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One stated set produces one record."
                ),
            ),
        ),
    ),
)