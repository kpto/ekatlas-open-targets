"""The pinned Reactome pathway files of the release mirror."""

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


class Reactome(Asset):

    options = AssetOptions(
        name="reactome",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the Reactome pathway files pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every pathway and every stated parent-child pathway "
                "relation the two pinned files state, across all species"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the Reactome pathway download fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "reactome"
            ),
            format="headerless-tsv",
            members={
                "reactome_pathways": "ReactomePathways.txt",
                "reactome_pathway_relations": "ReactomePathwaysRelation.txt",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the Reactome source relations: the pathway statements "
                "and the parent-child pathway relations the two pinned files "
                "state, exactly as the files state them, across every species "
                "they name.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the Reactome download; it does "
                        "not state current Reactome content. Neither file "
                        "states a Reactome release version or date, so the "
                        "snapshot's vintage is not carried by the data."
                    ),
                    Limitation(
                        "The files state no human-only scope: the pathway "
                        "file states every species it covers, and scoping to "
                        "human pathways is a decision a derived relation "
                        "declares, not the file's own claim."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Both files are tab-separated with no header row: the "
                    "pathway file states one row per pathway as its "
                    "identifier, name and species, and the relation file "
                    "states one row per parent-child pair as the parent "
                    "pathway identifier and the child pathway identifier."
                ),
                Claim(
                    "The columns are positional: the decoder assigns the "
                    "declared names by column order, so a file whose columns "
                    "are reordered would silently misread unless the "
                    "declaration is reordered with it."
                ),
                Claim(
                    "Every relation file endpoint appears as a pathway in the "
                    "pathway file, and the relation file states same-species "
                    "pairs only."
                ),
            ),
        ),
    )
