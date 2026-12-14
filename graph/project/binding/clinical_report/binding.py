"""Bind the three readable clinical-report providers to the report record."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Nullable,
    Operation,
    Purpose,
    Selection,
    node_binding,
    value_expression,
)

from project.graph.clinical_report.node import ClinicalReportNode
from project.relation.source.aact_trial_extractions import (
    AactTrialExtractions,
)
from project.relation.source.drugs_at_fda_applications import (
    DrugsAtFdaApplications,
)
from project.relation.source.ttd_indications import TtdIndications

ttd_key: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])

provider_key: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


ttd_indication_reports_binding = node_binding(
    target=ClinicalReportNode,
    rows=TtdIndications.row_source(),
    bind=lambda row: NodeValues(
        build_key=ttd_key(
            value_expression("ttd"),
            value_expression("|"),
            row.ttd_drug_id,
            value_expression("|"),
            row.indication,
            value_expression("|"),
            row.icd11,
            value_expression("|"),
            row.clinical_status,
        ).alter_rows().drop_null(),
        properties=ClinicalReportNode(),
    ),
    name="ttd_indication_reports",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ttd_indications relation fulfils the clinical-report "
                "use for the TTD provider as the platform's record of the "
                "curated drug-disease mapping's statements: each "
                "indication row supplies one report record, keyed by the "
                "declared TTD drug identifier, indication, ICD-11 entry "
                "and clinical-status composition, covering every "
                "indication row the pinned file states; the release "
                "publishes 30,310 TTD report rows after report-level "
                "processing this slice does not re-run, so this binding "
                "asserts the file's own 30,314 rows and per-record "
                "agreement with the release is not verified.",
                limitations=(
                    Limitation(
                        "The file states no row identity and the release's "
                        "TTD report identifier is a hash of row content; "
                        "the key here is the declared composition of the "
                        "row's stated values, and the file's column-label "
                        "row names a 'Disease entry' column the data rows "
                        "do not fill, so the key carries the three values "
                        "the rows state."
                    ),
                    Limitation(
                        "The record carries the clinical status as the "
                        "file states it — Approved, Phase 3, "
                        "Investigative, Terminated and the file's other "
                        "values — with no harmonisation onto any stage "
                        "vocabulary and no approval claim."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One indication row produces one report record, and "
                    "the declared composition names all 30,314 rows the "
                    "pinned file states without two rows colliding on one "
                    "key."
                ),
            ),
        ),
    ),
)


fda_application_reports_binding = node_binding(
    target=ClinicalReportNode,
    rows=DrugsAtFdaApplications.row_source(),
    bind=lambda row: NodeValues(
        build_key=provider_key(
            value_expression("fda"),
            value_expression("|"),
            row.application_number,
        ).alter_rows().drop_null(),
        properties=ClinicalReportNode(),
    ),
    name="fda_application_reports",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugs_at_fda_applications relation fulfils the "
                "clinical-report use for the FDA provider as the "
                "platform's record of the drug applications the FDA "
                "export states: each application supplies one report "
                "record, keyed by the declared FDA-provider composition "
                "of the application number the document states, covering "
                "all 29,460 applications the pinned document states; the "
                "release publishes 5,820 FDA report rows after a filter "
                "the document's policy does not state, so this binding "
                "over-asserts against the release and per-record "
                "agreement is not verified.",
                limitations=(
                    Limitation(
                        "The document's products and submissions — brand "
                        "names, marketing statuses, dosage forms, routes, "
                        "active ingredients, submission histories — back "
                        "no record here; a record asserts only that the "
                        "FDA document states the application, not its "
                        "approval, marketing or indication content."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One application row produces one report record, and "
                    "the declared composition names all 29,460 "
                    "applications the pinned document states without two "
                    "rows colliding on one key."
                ),
            ),
        ),
    ),
)


aact_trial_reports_binding = node_binding(
    target=ClinicalReportNode,
    rows=AactTrialExtractions.row_source(),
    bind=lambda row: NodeValues(
        build_key=provider_key(
            value_expression("aact"),
            value_expression("|"),
            row.trial_id,
        ).alter_rows().drop_null(),
        properties=ClinicalReportNode(),
    ),
    name="aact_trial_reports",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The aact_trial_extractions relation fulfils the "
                "clinical-report use for the AACT provider as the "
                "platform's record of the trial-text extractions the "
                "pinned extraction states: each trial extraction supplies "
                "one report record, keyed by the declared AACT-provider "
                "composition of the trial identifier the extraction "
                "states, covering every extraction the file states "
                "(239,208); the release publishes 172,433 AACT report "
                "rows from the trial registry after link building and "
                "filtering this slice does not re-run — the mirror stages "
                "the registry only as an undecoded PostgreSQL dump — so "
                "these records carry the extraction layer, not registry "
                "reports, and per-record agreement is not verified.",
                limitations=(
                    Limitation(
                        "A record here is a trial's extraction statement, "
                        "not a registry report: title, sponsor, phase, "
                        "dates and status are absent, the extraction's "
                        "nested drug and indication links are not carried, "
                        "and the drug intent and confidence are the model's "
                        "at its pinned revision."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One trial extraction row produces one report record, "
                    "and the declared composition names all 239,208 "
                    "extractions the pinned file states without two rows "
                    "colliding on one key."
                ),
            ),
        ),
    ),
)
