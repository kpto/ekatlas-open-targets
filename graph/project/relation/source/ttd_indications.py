"""The indication statements the pinned TTD full-data file makes.

The file states no row identity of its own — an indication row is a line
inside a drug block, and the release's report identifiers are hashes of row
content — so this relation states no contract; the record bindings declare
the composition they key on.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.ttd import Ttd


class TtdIndications(SourceRelation[Ttd]):
    options = SourceRelationOptions(
        name="ttd_indications",
        contract=Omitted,
    )

    ttd_drug_id: Field[str] = field(
        name="ttd_drug_id",
        definition=FieldDefinition(
            value=(
                "The TTD drug identifier the file states for the "
                "indication's drug block, in the file's TTDDRUID tag."
            ),
            null_meaning="The file states no TTD drug identifier.",
        ),
        meaning=Omitted,
    )
    drug_name: Field[str] = field(
        name="drug_name",
        definition=FieldDefinition(
            value=(
                "The drug name the file states for the drug block, in the "
                "file's DRUGNAME tag."
            ),
            null_meaning="The file states no drug name.",
        ),
        meaning=Omitted,
    )
    indication: Field[str] = field(
        name="indication",
        definition=FieldDefinition(
            value=(
                "The indication text the INDICATI row states, the first "
                "of the three values the record rows state."
            ),
            null_meaning="The row states no indication text.",
        ),
        meaning=Omitted,
    )
    icd11: Field[str] = field(
        name="icd11",
        definition=FieldDefinition(
            value=(
                "The ICD-11 entry the INDICATI row states, with the "
                "file's own 'ICD-11: ' prefix, or '#N/A' where the file "
                "states none."
            ),
            null_meaning="The row states no ICD-11 entry.",
        ),
        meaning=Omitted,
    )
    clinical_status: Field[str] = field(
        name="clinical_status",
        definition=FieldDefinition(
            value=(
                "The clinical status the INDICATI row states for the "
                "indication, in the file's own vocabulary (Approved, "
                "Phase 3, Investigative, Terminated, ...)."
            ),
            null_meaning="The row states no clinical status.",
        ),
        meaning=Omitted,
    )
