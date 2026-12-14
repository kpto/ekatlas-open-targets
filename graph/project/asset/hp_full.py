"""The pinned HPO full OLS export behind the disease_hpo terms."""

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


class HpFull(Asset):

    options = AssetOptions(
        name="hp_full",
        version="2026-09-01",
        profile=AssetProfile(
            subject=(
                "the Human Phenotype Ontology full OLS export pinned for "
                "the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every node the export states — the Human Phenotype "
                "Ontology and the ontologies HPO imports — and the edges "
                "between them"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the export's own graph metadata dates it 2026-09-01; the "
                "document states one graph, and the decoder reads that "
                "first graph"
            ),
        ),
        layout=AssetLayout(
            kind="obo-graph-json",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "disease"
            ),
            format="obo-graph-json",
            members={
                "hp_node": "hp-full.json#graphs.0.nodes",
                "hp_edge": "hp-full.json#graphs.0.edges",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the disease_hpo source relations: every term the "
                "pinned HPO full export states, the ontologies HPO imports "
                "included, exactly as the export states them.",
                limitations=(
                    Limitation(
                        "A full OLS export of HPO v2026-09-01; it does not "
                        "state current HPO content."
                    ),
                    Limitation(
                        "The export embeds the ontologies HPO imports — "
                        "Uberon, GO, CHEBI, CL, PATO, PR, MPATH, NBO, "
                        "HsapDv and RO terms among its nodes — and states "
                        "no boundary marking which ontology a term belongs "
                        "to."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The export's node identifiers are full URLs; the "
                    "underscore CURIE a consumer quotes is the URL's last "
                    "segment, which the export does not restate as a field."
                ),
            ),
        ),
    )