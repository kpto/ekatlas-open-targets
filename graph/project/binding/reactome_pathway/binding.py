from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.reactome_pathway.node import ReactomePathwayNode
from project.relation.derived.reactome_human_pathways.relation import (
    ReactomeHumanPathways,
)


reactome_pathway_binding = node_binding(
    target=ReactomePathwayNode,
    rows=ReactomeHumanPathways.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.pathway_id.alter_rows().drop_null(),
        properties=ReactomePathwayNode(),
    ),
    name="reactome_human_pathway_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_human_pathways relation fulfils the reactome "
                "pathway use as the platform's record of the pathway "
                "vocabulary: each row supplies one pathway record, keyed by "
                "the pathway identifier the file states, covering every human "
                "pathway the pinned file states; the release's reactome "
                "dataset likewise covers 2,889 human pathways, so the counts "
                "agree, but the release's records carry a computed hierarchy "
                "over them that this binding does not derive.",
                limitations=(
                    Limitation(
                        "The release publishes 2,889 human pathways "
                        "(metrics reactomeTotalCount), the same count this "
                        "binding asserts; but the release's records carry "
                        "computed ancestors, descendants, children, parents "
                        "and root-to-pathway paths, and this binding's records "
                        "carry none of those derivations — the directly "
                        "stated parent-child pairs are carried as edges, not "
                        "as a computed hierarchy."
                    ),
                    Limitation(
                        "The human scope is a string equality on 'Homo "
                        "sapiens' — identity by name, which the file does not "
                        "resolve — so a pathway the file states under a "
                        "different species label is outside this scope."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One human pathway row produces one pathway record."
                ),
            ),
        ),
    ),
)
