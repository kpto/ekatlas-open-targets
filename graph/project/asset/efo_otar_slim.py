"""The pinned EFO-OTAR-slim disease and phenotype ontology."""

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


class EfoOtarSlim(Asset):

    options = AssetOptions(
        name="efo_otar_slim",
        version="3.90.0",
        profile=AssetProfile(
            subject=(
                "the EFO-OTAR-slim disease and phenotype ontology, v3.90.0 "
                "(2026-10-16)"
            ),
            coverage=(
                "every class and property the slim graph states, merged from "
                "EFO, MONDO, OBA, Orphanet, HP, GO and the OTAR additions"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="the OBO Graph JSON export pinned for this release",
        ),
        layout=AssetLayout(
            kind="obo-graph-json",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "disease"
            ),
            format="obo-graph-json",
            members={
                "efo_node": "efo_otar_slim.json#graphs.0.nodes",
                "efo_edge": "efo_otar_slim.json#graphs.0.edges",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the disease-namespace source relations: the terms, "
                "properties and hierarchy links the platform's disease and "
                "phenotype namespace is scoped from, exactly as the pinned "
                "slim graph states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of EFO-OTAR-slim v3.90.0; it does "
                        "not state current EFO content."
                    ),
                    Limitation(
                        "The document states one graph; the decoder reads "
                        "that first graph's nodes and edges and nothing else "
                        "the document may carry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The graph's node identifiers are full URLs; the CURIE a "
                    "consumer quotes is the last path segment, which the "
                    "graph does not restate as a field."
                ),
            ),
        ),
    )