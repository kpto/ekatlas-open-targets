"""The pinned probe-compound links file of the release mirror."""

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


class ProbeCompoundLinks(Asset):

    options = AssetOptions(
        name="probe_compound_links",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the probe-compound links file pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "every linked compound the pinned file states, across the "
                "identifier sources it links"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the probe source's compound-links export fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "chemicalprobes"
            ),
            format="csv",
            members={
                "probe_compound_links": "probes_links.csv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the probe-links source relation: every linked "
                "compound the pinned file states, with the cross-reference "
                "identifiers the file gives it, exactly as the file states "
                "them.",
                limitations=(
                    Limitation(
                        "The file links every compound of the probe "
                        "source's universe — 145,836 rows, measured — not "
                        "merely the workbook's probes; the workbook's "
                        "probes are a subset the file states, and the file "
                        "states compounds the workbook does not."
                    ),
                    Limitation(
                        "The file states no version or date; the snapshot's "
                        "vintage is not carried by the data."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is comma-separated text with one header row: "
                    "one row per linked compound as its internal compound "
                    "identifier, its probe identifier, its name, its "
                    "structure and the cross-reference identifiers its "
                    "columns state."
                ),
                Claim(
                    "The file states 145,836 linked compounds, each on its "
                    "own row under its probe identifier, measured."
                ),
            ),
        ),
    )
