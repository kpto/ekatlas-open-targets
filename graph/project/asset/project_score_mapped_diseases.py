"""The pinned ProjectScore mapped-diseases file of the release mirror."""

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


class ProjectScoreMappedDiseases(Asset):

    options = AssetOptions(
        name="project_score_mapped_diseases",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the ProjectScore mapped-diseases file pinned for the Open "
                "Targets 26.12 release mirror"
            ),
            coverage=(
                "every disease-association entry the pinned file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the ProjectScore mapped-diseases download fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="tsv",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence" / "project_score"
            ),
            format="csv",
            members={
                "project_score_mapped_diseases": "mapped_diseases.tsv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the ProjectScore mapped-diseases source relation: "
                "every disease-association entry the pinned file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the ProjectScore download; it "
                        "does not state current ProjectScore content."
                    ),
                    Limitation(
                        "The file arrives pre-mapped: its target and disease "
                        "identifier columns carry Ensembl and EFO "
                        "identifiers the upstream ProjectScore pipeline "
                        "resolved; the pinned inputs do not document that "
                        "resolution."
                    ),
                    Limitation(
                        "The directory's cell-types file backs no relation "
                        "here."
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
                    "The file states one row per cancer type, gene symbol "
                    "and disease association."
                ),
            ),
        ),
    )