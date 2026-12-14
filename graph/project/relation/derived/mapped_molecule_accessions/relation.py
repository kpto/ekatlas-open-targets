"""The distinct molecule accessions the two pinned mappings name."""

from typing import cast

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    RowSource,
    computed_field,
)

from project.relation.source.clinical_report_drug_mappings import (
    ClinicalReportDrugMappings,
)
from project.relation.source.literature_mechanism_statements import (
    LiteratureMechanismStatements,
)

mapped_rows = (
    ClinicalReportDrugMappings.row_source()
    .union(
        cast(
            RowSource[ClinicalReportDrugMappings],
            LiteratureMechanismStatements.row_source(),
        ),
    )
    .where(
        lambda row: row.molecule_id.alter_rows().drop_null()
        .equals(row.molecule_id.alter_rows().drop_null())
    )
    .distinct()
)


class MappedMoleculeAccessions(DerivedRelation(mapped_rows)):
    options = DerivedRelationOptions(
        name="mapped_molecule_accessions",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct molecule accession the pinned "
                    "clinical-report mapping or the pinned literature "
                    "mechanism-of-action extraction names"
                ),
                identity=("molecule_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State what the two pinned mappings name: the distinct "
                    "molecule accessions the clinical-report ChEMBL mapping "
                    "and the literature mechanism-of-action extraction each "
                    "state for a drug, as accessions the mappings state "
                    "them.",
                    limitations=(
                        Limitation(
                            "The clinical-report mapping is the release "
                            "pipeline's own resolution of clinical-report "
                            "drugs to accessions — name-based upstream of "
                            "this slice; this relation restates the "
                            "accessions the pipeline resolved, not the "
                            "resolution."
                        ),
                        Limitation(
                            "An accession may name a molecule the pinned "
                            "intermediate does not state; nothing here "
                            "restricts the accessions to the molecules the "
                            "intermediate states."
                        ),
                        Limitation(
                            "The AACT mechanism-of-action asset names drugs "
                            "by trial text only and states no accession; "
                            "the literature extraction is the only "
                            "mechanism-of-action input present as "
                            "accessions."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one distinct molecule accession named "
                        "by either pinned mapping."
                    ),
                ),
            ),
        ),
    )

    molecule_id = computed_field(
        mapped_rows.shape.molecule_id.alter_rows().drop_null(),
        definition=FieldDefinition(
            "The molecule accession the mapping states; a ChEMBL accession "
            "where the mappings state one.",
        ),
        meaning=Omitted,
    )