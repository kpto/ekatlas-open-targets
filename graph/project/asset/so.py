"""The pinned Sequence Ontology export of the release mirror."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)


class So(Asset):

    options = AssetOptions(
        name="so",
        version="2026-08-07",
        profile=AssetProfile(
            subject=(
                "the Sequence Ontology OLS export pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every node the export states — classes and properties of "
                "the Sequence Ontology"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the OBO Graph JSON export whose own graph metadata dates "
                "it 2026-08-07"
            ),
        ),
        layout=AssetLayout(
            kind="obo-graph-json",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "so"
            ),
            format="obo-graph-json",
            members={
                "so_node": "so.json#graphs.0.nodes",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the sequence-term source relation: every node the "
                "pinned Sequence Ontology export states, exactly as the "
                "export states them.",
                limitations=(
                    Limitation(
                        "An OLS snapshot of the 2026-08-07 SO release; its "
                        "version statement is the export's own, and it does "
                        "not state current Sequence Ontology content."
                    ),
                    Limitation(
                        "The document states a graph's nodes, edges and "
                        "metadata; only the nodes member is in scope here — "
                        "the hierarchy edges and graph metadata back no "
                        "relation this slice reads."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The export's node identifiers are full URLs; the CURIE "
                    "a consumer quotes is the last path segment, which the "
                    "export does not restate as a field."
                ),
            ),
        ),
    )