"""The edge from a parent Reactome pathway to the child pathway beneath it."""

from ekatlas import (
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    Purpose,
)

from project.graph.reactome_pathway.node import ReactomePathwayNode


class ParentOfEdge(Edge[ReactomePathwayNode, ReactomePathwayNode]):

    options = EdgeOptions(
        name="reactome_pathway_parent_of",
        annotations=(EdgeLabel("PARENT_OF"),),
        meaning=Meaning(
            purpose=Purpose(
                "Carry the stated pathway hierarchy as the platform's record "
                "of the Reactome pathway structure: one human pathway is the "
                "parent of another human pathway, exactly as the relation "
                "file states it, for a researcher following the pathway "
                "vocabulary's structure.",
                limitations=(
                    Limitation(
                        "The edge states the directly-stated parent-child "
                        "pair; it is not a transitive closure, and the "
                        "release's computed ancestors, descendants and "
                        "root-to-pathway paths — and the cycle-breaking that "
                        "makes them possible — are not derived here."
                    ),
                    Limitation(
                        "The relation file states no property of a pair beyond "
                        "the two identifiers, so the edge carries no relation "
                        "type, weight or date."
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
    )
