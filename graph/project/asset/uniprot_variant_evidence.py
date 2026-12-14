"""The pinned UniProt variants evidence file, scoped to its evidence rows."""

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


class UniProtVariantEvidence(Asset):

    options = AssetOptions(
        name="uniprot_variant_evidence",
        version="26.12",
        profile=AssetProfile(
            subject=(
                "the UniProt variant evidence rows of the pinned UniProt "
                "variants evidence file for the Open Targets 26.12 release "
                "mirror"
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
                "uniprot_variant_evidence_rows": "uniprot_variants.json.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the UniProt variant evidence source relation: the "
                "evidence rows the pinned UniProt variants file states, "
                "exactly as the file states them.",
                limitations=(
                    Limitation(
                        "A pinned snapshot of the release's evidence mirror; "
                        "it does not state current UniProt content."
                    ),
                    Limitation(
                        "The file states no row identity and repeats rows "
                        "verbatim: its 47,867 rows state 39,844 distinct "
                        "rows."
                    ),
                    Limitation(
                        "The file's rows carry target accessions and mapped "
                        "disease identifiers an upstream curation export "
                        "resolved; the pinned inputs do not document that "
                        "resolution."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The file is newline-delimited JSON, gzipped: one JSON "
                    "object per line; the engine's JSON reader decodes it."
                ),
                Claim(
                    "Every stated row carries the same datasource label "
                    "'uniprot_variants', the same datatype "
                    "'genetic_association' and the same target modulation "
                    "'up_or_down'."
                ),
            ),
        ),
    )