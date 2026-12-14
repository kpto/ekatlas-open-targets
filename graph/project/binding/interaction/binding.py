from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.interaction.node import InteractionNode
from project.relation.derived.interaction.relation import Interaction


interaction_binding = node_binding(
    target=InteractionNode,
    rows=Interaction.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.interaction_key.alter_rows().drop_null(),
        properties=InteractionNode(),
    ),
    name="stated_interactions",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interaction relation fulfils the interaction use as "
                "the platform's record of stated molecular interactions: "
                "each statement row supplies one interaction record, keyed "
                "by the declared composition of source, both interactor "
                "identities and both stated roles, covering every "
                "statement the two pinned sources make for two named "
                "interactors; the 180 export statements stated without a "
                "second interactor are outside the statement relations "
                "and supply no record, and no record here carries a "
                "resolved target identity, a score the source does not "
                "state, or the release's reverse duplication of the "
                "export's families.",
                limitations=(
                    Limitation(
                        "The release publishes 12,067,375 interaction rows "
                        "after resolving interactors to Ensembl genes, "
                        "dropping statements whose first interactor maps "
                        "to no target and duplicating the export's "
                        "families in reverse; this binding asserts "
                        "11,613,440 — the sources' own statements — a "
                        "coverage difference a consumer must be told.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One statement row produces one interaction record."
                ),
            ),
        ),
    ),
)