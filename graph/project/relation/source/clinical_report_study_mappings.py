"""The study-drug-disease links the pinned clinical-report mapping states.

The drug slice reads only the drug accession from this mapping through its
own relation; this relation states the mapping's full link shape — the
study, the drug and disease identities and the source names — for the
clinical family's pair aggregation.
"""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.clinical_report_chembl_mapping import (
    ClinicalReportChemblMapping,
)


class ClinicalReportStudyMappings(SourceRelation[ClinicalReportChemblMapping]):
    options = SourceRelationOptions(
        name="clinical_report_study_mappings",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per study-drug-disease link the pinned "
                    "clinical-report mapping states"
                ),
                identity=(
                    "studyId", "drugId", "diseaseId",
                    "drugFromSource", "diseaseFromSource",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the resolved study links the release's "
                    "clinical-report mapping makes: every link the pinned "
                    "mapping states between a clinical-report study and "
                    "the ChEMBL drug and disease identities it resolved "
                    "for it, with the source names the mapping gives each "
                    "side.",
                    limitations=(
                        Limitation(
                            "The mapping is the release pipeline's own "
                            "resolution of clinical-report drugs and "
                            "diseases; the trial texts and name mining "
                            "behind that resolution are not re-derived "
                            "here, and a link the pipeline dropped is "
                            "absent, not flagged."
                        ),
                        Limitation(
                            "The mapping keys each link by its full "
                            "five-column composition: the same study, "
                            "drug and disease under different source "
                            "names is a different link row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one study-drug-disease link the "
                        "mapping states; no two rows share the study, "
                        "drug, disease and source-name composition. The "
                        "mapping states 363,144 such links over 117,186 "
                        "studies, with no null identity on any link."
                    ),
                ),
            ),
        ),
    )

    study_id: Field[str] = field(
        name="studyId",
        definition=FieldDefinition(
            value=(
                "The clinical-report study identifier the mapping states "
                "for the link."
            ),
            null_meaning="The mapping states no study identifier.",
        ),
        meaning=Omitted,
    )
    drug_id: Field[str] = field(
        name="drugId",
        definition=FieldDefinition(
            value=(
                "The ChEMBL accession the mapping resolved the "
                "clinical-report drug to."
            ),
            null_meaning="The mapping states no drug accession.",
        ),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        name="diseaseId",
        definition=FieldDefinition(
            value=(
                "The disease accession the mapping resolved the "
                "clinical-report disease to."
            ),
            null_meaning="The mapping states no disease accession.",
        ),
        meaning=Omitted,
    )
    drug_from_source: Field[str] = field(
        name="drugFromSource",
        definition=FieldDefinition(
            value=(
                "The drug name as the clinical-report source stated it, "
                "before the mapping's resolution."
            ),
            null_meaning="The source stated no drug name.",
        ),
        meaning=Omitted,
    )
    disease_from_source: Field[str] = field(
        name="diseaseFromSource",
        definition=FieldDefinition(
            value=(
                "The disease name as the clinical-report source stated "
                "it, before the mapping's resolution."
            ),
            null_meaning="The source stated no disease name.",
        ),
        meaning=Omitted,
    )
