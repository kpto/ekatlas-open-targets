"""The platform's clinical-report record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class ClinicalReportNode(Node):

    options = NodeOptions(
        name="clinical_report",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one provider's statement of a drug's clinical use "
                "as the platform's clinical-report record: the record a "
                "researcher reaches when asking what a pinned provider "
                "states about a drug — a curated drug-disease indication, "
                "an FDA drug application, a trial's extracted drug use.",
                limitations=(
                    Limitation(
                        "The release's clinical-report dataset mixes six "
                        "providers — trial registry, curated "
                        "drug-disease mapping, drug labels, two "
                        "regulatory agencies and mined text — under one "
                        "row grain, and a stage value means different "
                        "things per provider; this record is bound per "
                        "provider, so a record's meaning is the provider "
                        "binding that supplied it, and no harmonised "
                        "stage, drug or disease identity is carried here."
                    ),
                    Limitation(
                        "The mirror stages only three providers readably: "
                        "the TTD export, the FDA application document and "
                        "the AACT trial-text extraction. The EMA workbook "
                        "and the PMDA document have no shipped reader, "
                        "and the AACT trial registry is staged only as a "
                        "2.5GB PostgreSQL dump this slice does not "
                        "decode; records for those providers, and "
                        "registry-level metadata (title, sponsor, phase, "
                        "dates, status) for the AACT provider, are absent."
                    ),
                    Limitation(
                        "A record is keyed by the declared "
                        "provider-and-source-key composition, not by the "
                        "release's report identifier, which is a hash of "
                        "provider-specific content this slice does not "
                        "reproduce."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A clinical-report record is one provider's statement "
                    "about a drug's clinical use, as the pinned provider "
                    "file states it."
                ),
            ),
        ),
    )
