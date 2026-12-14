from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
)

from project.graph.reactome_pathway.parent_of__reactome_pathway import (
    ParentOfEdge,
)
from project.relation.derived.reactome_human_pathway_relations.relation import (
    ReactomeHumanPathwayRelations,
)


reactome_parent_of_binding = edge_binding(
    target=ParentOfEdge,
    rows=ReactomeHumanPathwayRelations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.parent_pathway_id.alter_rows().drop_null()
        .append("|")
        .append(row.child_pathway_id.alter_rows().drop_null()),
        source_build_key=row.parent_pathway_id.alter_rows().drop_null(),
        target_build_key=row.child_pathway_id.alter_rows().drop_null(),
        properties=ParentOfEdge(),
    ),
    name="reactome_human_pathway_hierarchy",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_human_pathway_relations relation fulfils the "
                "pathway-hierarchy use as the platform's record of the stated "
                "Reactome structure: each stated parent-child relation "
                "supplies one edge from the parent pathway record to the "
                "child pathway record, keyed by the pair of pathway "
                "identifiers, covering every relation the pinned file states "
                "whose parent is a human pathway; the edge is the directly "
                "stated pair, not the release's computed transitive "
                "hierarchy.",
                limitations=(
                    Limitation(
                        "The release computes a hierarchy — ancestors, "
                        "descendants, children, parents and root-to-pathway "
                        "paths — over the human pathways under a "
                        "cycle-breaking policy; this binding asserts the "
                        "2,905 directly stated human parent-child relations "
                        "and derives no transitive closure, so a consumer "
                        "following these edges sees one step of the structure "
                        "the release's computed paths span."
                    ),
                    Limitation(
                        "The relation file states same-species pairs and no "
                        "property of a pair beyond the two identifiers, so "
                        "scoping to human parents states exactly the human "
                        "relations and the edge carries no type, weight or "
                        "date."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One stated parent-child relation produces one edge from "
                    "the parent pathway record to the child pathway record."
                ),
            ),
        ),
    ),
)
