"""The pinned PanelApp gene-list file of the release mirror."""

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


class PanelAppGeneList(Asset):

    options = AssetOptions(
        name="panelapp_gene_list",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the PanelApp gene list pinned for the Open Targets 26.12 "
                "release mirror"
            ),
            coverage=(
                "every gene-in-panel entry the pinned gene list states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the PanelApp gene-list download fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "panelapp"
            ),
            format="csv",
            members={
                "panelapp_gene_list": "panel_app.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the PanelApp gene-list source relation: every "
                "gene-in-panel entry the pinned gene list states, exactly "
                "as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the PanelApp download; it does "
                        "not state current PanelApp content."
                    ),
                    Limitation(
                        "The file's other columns — the GRCh37 identifiers, "
                        "the gene locations, the tags and the super-panel "
                        "fields — back no relation here."
                    ),
                    Limitation(
                        "The directory's panels.jsonl — the panel-level "
                        "metadata with the panels' publications — backs no "
                        "relation here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is tab-separated with a header row; the "
                    "engine's CSV reader decodes it by the file's own header "
                    "names."
                ),
                Claim(
                    "The file states no row identifier, but no gene is "
                    "stated twice within one panel."
                ),
            ),
        ),
    )