"""The disease lineages the platform's disease hierarchy states."""

from typing import cast

from ekatlas import (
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
    RowSource,
    computed_field,
)

from project.modules.ancestor_closure import ancestor_closure
from project.relation.derived.disease_ancestor_closure._stage import (
    DirectIsaLinks,
    NamespaceSelfLinks,
)

lineage_links = DirectIsaLinks.row_source().union(
    cast(
        RowSource[DirectIsaLinks],
        NamespaceSelfLinks.row_source(),
    ),
)

closure_rows = lineage_links.custom_op(ancestor_closure)


class DiseaseAncestorClosure(DerivedRelation(closure_rows)):
    options = DerivedRelationOptions(
        name="disease_ancestor_closure",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per namespace disease and each namespace "
                    "disease above it under is_a, itself included"
                ),
                identity=("term", "ancestor"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the disease lineages of the platform's disease "
                    "namespace: for every disease of the namespace, the "
                    "disease itself and every namespace disease above it "
                    "under the is_a hierarchy, so a researcher can tell "
                    "which broader diseases a target associated with one "
                    "disease is also associated with.",
                    limitations=(
                        Limitation(
                            "The hierarchy is read through is_a edges only: "
                            "the pinned graph's part-of and sub-property "
                            "links are not ancestry — the reference's "
                            "disease index also reads is_a alone — and a "
                            "disease above another by a part-of link alone "
                            "is not here."
                        ),
                        Limitation(
                            "The lineages are confined to the namespace's "
                            "surviving terms: an ancestor the label or "
                            "cross-reference resolution supersedes, or the "
                            "pinned snapshot lacks, states no link and ends "
                            "the chain — the reference's disease index walks "
                            "every EFO term, so its lineages can be longer."
                        ),
                        Limitation(
                            "The closure carries no depth limit: the "
                            "reference walks ancestors to a fixed point and "
                            "so does this; the chain length is the pinned "
                            "graph's own."
                        ),
                        Limitation(
                            "A lineage states the namespace's structure: a "
                            "disease's place in it asserts nothing about "
                            "any target's association with it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one namespace disease and one namespace "
                        "disease above it under is_a, or the disease "
                        "itself; no two rows name the same pair."
                    ),
                    Claim(
                        "Every is_a chain inside the namespace appears: if "
                        "one disease stands above another under is_a "
                        "however many links, the row names both."
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        closure_rows.shape.term,
        definition=FieldDefinition(
            "The disease CURIE whose ancestry is stated.",
        ),
        meaning=Omitted,
    )
    ancestor = computed_field(
        closure_rows.shape.ancestor,
        definition=FieldDefinition(
            "The disease CURIE above term under is_a, or term itself.",
        ),
        meaning=Omitted,
    )
