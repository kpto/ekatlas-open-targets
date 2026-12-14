"""The platform's drug-mechanism evidence record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class DrugMechanismEvidenceNode(Node):

    options = NodeOptions(
        name="drug_mechanism_evidence",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one trial-or-literature mechanism candidate "
                "statement as the platform's evidence record: the record a "
                "researcher reaches when asking what the release's "
                "candidate extraction states about how a drug acts, with "
                "the accessions and target genes the pipeline resolved for "
                "it.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the pinned "
                        "candidate extraction states this mechanism "
                        "candidate; it asserts no mechanistic, causal or "
                        "clinical claim, and the curated ChEMBL mechanism "
                        "regime — the release's principal regime — is "
                        "absent from these records, because this graph "
                        "does not decode the release's ChEMBL dump."
                    ),
                    Limitation(
                        "The release gates which candidates it publishes "
                        "by confidence and stage policy this graph does "
                        "not re-derive; a record here is a candidate the "
                        "extraction states, not a mechanism the release "
                        "publishes."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition "
                        "of the candidate's regime, quote document, "
                        "parent accession, mechanism text, statement type "
                        "and quote; it carries no platform accession as "
                        "its key."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A drug-mechanism evidence record is one mechanism "
                    "candidate the pinned extraction states for a drug, "
                    "with the accessions, target genes, confidence and "
                    "evidence text the pipeline gives it."
                ),
            ),
        ),
    )
