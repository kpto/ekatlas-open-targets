"""The pinned Cell Ontology, Uberon and EFO exports behind the biosample index."""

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


class BiosampleOntologies(Asset):

    options = AssetOptions(
        name="biosample_ontologies",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Cell Ontology, Uberon and EFO OBO Graph JSON exports "
                "pinned for the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every node the three exports state, plus the EFO export's "
                "edges"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the OBO Graph JSON exports fetched for this release; each "
                "document states one graph, and the decoder reads that "
                "first graph"
            ),
        ),
        layout=AssetLayout(
            kind="obo-graph-json",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "biosample"
            ),
            format="obo-graph-json",
            members={
                "biosample_cl_node": "cl.json#graphs.0.nodes",
                "biosample_uberon_node": "uberon.json#graphs.0.nodes",
                "biosample_efo_node": "efo.json#graphs.0.nodes",
                "biosample_efo_edge": "efo.json#graphs.0.edges",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the biosample index's source relations: the tissue, "
                "cell-type and cell-line terms and the EFO hierarchy links "
                "the platform's biosample namespace is merged from, exactly "
                "as the three pinned exports state them.",
                limitations=(
                    Limitation(
                        "Pinned snapshots of the release mirror; they do not "
                        "state current ontology content."
                    ),
                    Limitation(
                        "Each export embeds the ontologies the exported one "
                        "imports — the Cell Ontology export states GO, "
                        "Uberon, taxonomy and chemistry terms beside its own "
                        "— and the exports state no boundary between a "
                        "biosample term and an imported one."
                    ),
                    Limitation(
                        "Only the EFO export's edges are in scope here; the "
                        "Cell Ontology and Uberon exports' edges back no "
                        "relation this slice reads."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The exports' node identifiers are URLs of several "
                    "shapes; only the two prefixes the release strips are "
                    "stated here, and the documents restate no CURIE field."
                ),
            ),
        ),
    )