"""The clinical-report drug mappings the pinned mapping states.

The slice reads only the drug accession the mapping states, so the
relation states no contract; the mapped-accession relation that unions the
present mappings carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.clinical_report_chembl_mapping import (
    ClinicalReportChemblMapping,
)


class ClinicalReportDrugMappings(SourceRelation[ClinicalReportChemblMapping]):
    options = SourceRelationOptions(
        name="clinical_report_drug_mappings",
        contract=Omitted,
    )

    molecule_id: Field[str] = field(
        name="drugId",
        definition=FieldDefinition(
            value=(
                "The ChEMBL accession the mapping resolved its "
                "clinical-report drug to."
            ),
            null_meaning=(
                "The mapping states no accession for this row's drug."
            ),
        ),
        meaning=Omitted,
    )