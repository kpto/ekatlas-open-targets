"""The pinned chemical-probe workbook of the release mirror."""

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


class ChemicalProbes(Asset):

    options = AssetOptions(
        name="chemical_probes",
        version="2026-09-18",
        profile=AssetProfile(
            subject=(
                "the chemical-probe workbook pinned for the Open Targets "
                "26.12 release mirror"
            ),
            coverage=(
                "the probe entries and the probe-target annotations the "
                "two pinned sheets state"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the chemical-probe workbook fetched for this release; the "
                "workbook's own properties date it 2026-09-18 and it "
                "states no version of its own"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "target" / "chemicalprobes"
            ),
            format="xlsx-sheet",
            members={
                "probe_targets": (
                    "probes.xlsx#PROBES TARGETS:"
                    "pdid|compound_name|action|target|gene_name|organism|"
                    "control_name|P&D probe-likeness score|"
                    "Cells score (Chemical Probes.org)|"
                    "Organisms score (Chemical Probes.org)"
                ),
                "probe_entries": (
                    "probes.xlsx#PROBES:pdid|compound_name|control_name|"
                    "High-quality chemical probes|experimental probe|"
                    "calculated probe"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the probe source relations: the probe-target "
                "annotations and the probe entries the two pinned sheets "
                "of the workbook state, exactly as the sheets state them.",
                limitations=(
                    Limitation(
                        "The workbook states eleven sheets; this asset "
                        "declares the two the probe index reads — the "
                        "target annotations and the probe entries — and "
                        "the other nine, including the compound-set "
                        "tables the release's URL column reads, back no "
                        "relation here."
                    ),
                    Limitation(
                        "The workbook states no version or release date "
                        "of its own; the date this asset carries is the "
                        "workbook's own properties' creation and "
                        "modification date."
                    ),
                    Limitation(
                        "Sheet membership is stated in one-hot columns "
                        "whose names carry spaces and ampersands; the "
                        "asset member names the sheet's header texts, and "
                        "the decoder resolves each against the sheet's own "
                        "header row — failing when the sheet states no "
                        "such header — while assigning the columns "
                        "positionally in the relation's declaration order, "
                        "so a reordered header would misread unless the "
                        "member is reordered with it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The workbook is an Office Open XML package: a zip of "
                    "XML parts whose sheets state a header row of column "
                    "names and one row per annotation or probe; the "
                    "target sheet states 1,511 annotation rows and the "
                    "probe sheet 1,511 probe rows, measured."
                ),
            ),
        ),
    )
