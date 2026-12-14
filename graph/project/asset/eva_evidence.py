"""The pinned EVA evidence file, scoped to its evidence rows."""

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


class EvaEvidence(Asset):

    options = AssetOptions(
        name="eva_evidence",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the EVA evidence rows of the pinned EVA evidence file for "
                "the Open Targets 26.12 release mirror"
            ),
            coverage=(
                "every variant-disease evidence row the pinned file states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the newline-delimited JSON evidence file fetched for this "
                "release"
            ),
        ),
        layout=AssetLayout(
            kind="ndjson-gzip",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "evidence"
            ),
            format="json",
            members={
                "eva_evidence_rows": "eva.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the EVA evidence source relation: the evidence rows "
                "the pinned EVA file states, exactly as the file states "
                "them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence mirror; "
                        "it does not state current EVA content."
                    ),
                    Limitation(
                        "The file's rows arrive already harmonised: they "
                        "carry Ensembl gene, MONDO disease and "
                        "sequence-ontology consequence identifiers an "
                        "upstream export resolved; the pinned inputs do not "
                        "document that resolution."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is newline-delimited JSON, gzipped: one JSON "
                    "object per line; the engine's JSON reader decodes it."
                ),
                Claim(
                    "The file states one export with two datasources: the "
                    "'eva' label (4,219,185 rows, datatype "
                    "'genetic_association') and the 'eva_somatic' label "
                    "(9,611 rows, datatype 'somatic_mutation')."
                ),
            ),
        ),
    )