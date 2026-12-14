"""The curation entries the pinned ClinGen download states.

The file states no row identifier of its own, so this relation states no
contract; the evidence relation that declares the composition it keys on
carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.clingen import Clingen


class ClingenRows(SourceRelation[Clingen]):
    options = SourceRelationOptions(
        name="clingen_rows",
        contract=Omitted,
    )

    gene_symbol: Field[str] = field(
        name="GENE SYMBOL",
        definition=FieldDefinition(
            value="The gene symbol the file states for the entry.",
            null_meaning="The file states no gene symbol for this entry.",
        ),
        meaning=Omitted,
    )
    gene_hgnc_id: Field[str] = field(
        name="GENE ID (HGNC)",
        definition=FieldDefinition(
            value=(
                "The gene's HGNC identifier as the file states it, in the "
                "file's own 'HGNC:n' form."
            ),
            null_meaning=(
                "The file states no HGNC identifier for this entry."
            ),
        ),
        meaning=Omitted,
    )
    disease_label: Field[str] = field(
        name="DISEASE LABEL",
        definition=FieldDefinition(
            value="The disease name the file states for the entry.",
            null_meaning="The file states no disease name for this entry.",
        ),
        meaning=Omitted,
    )
    disease_mondo_id: Field[str] = field(
        name="DISEASE ID (MONDO)",
        definition=FieldDefinition(
            value=(
                "The disease's MONDO identifier as the file states it, in the "
                "file's own 'MONDO:n' form."
            ),
            null_meaning=(
                "The file states no MONDO identifier for this entry."
            ),
        ),
        meaning=Omitted,
    )
    moi: Field[str] = field(
        name="MOI",
        definition=FieldDefinition(
            value=(
                "The mode of inheritance the file states for the gene-disease "
                "pair, in the file's own abbreviation."
            ),
            null_meaning=(
                "The file states no mode of inheritance for this entry."
            ),
        ),
        meaning=Omitted,
    )
    sop: Field[str] = field(
        name="SOP",
        definition=FieldDefinition(
            value="The SOP the file states for the entry, in its own terms.",
            null_meaning="The file states no SOP for this entry.",
        ),
        meaning=Omitted,
    )
    classification: Field[str] = field(
        name="CLASSIFICATION",
        definition=FieldDefinition(
            value=(
                "The gene-disease validity classification the curation "
                "states for the entry, in ClinGen's own vocabulary."
            ),
            null_meaning=(
                "The curation states no classification for this entry."
            ),
        ),
        meaning=Omitted,
    )
    online_report: Field[str] = field(
        name="ONLINE REPORT",
        definition=FieldDefinition(
            value=(
                "The online report the file states for the curation, as the "
                "file's own pointer to it."
            ),
            null_meaning="The file states no online report for this entry.",
        ),
        meaning=Omitted,
    )
    classification_date: Field[str] = field(
        name="CLASSIFICATION DATE",
        definition=FieldDefinition(
            value=(
                "The date the curation states for the classification, as the "
                "file's own timestamp text; the decoder preserves that text "
                "and parses no zone from it."
            ),
            null_meaning=(
                "The curation states no classification date for this entry."
            ),
        ),
        meaning=Omitted,
    )
    gcep: Field[str] = field(
        name="GCEP",
        definition=FieldDefinition(
            value=(
                "The gene curation expert panel the file states for the "
                "entry, by the panel's name."
            ),
            null_meaning="The file states no expert panel for this entry.",
        ),
        meaning=Omitted,
    )
