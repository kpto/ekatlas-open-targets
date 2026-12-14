"""The evidence rows the pinned UniProt variants evidence file states.

The file states no row identity of its own, so this relation states no
contract; the evidence relation that declares the composition it keys on
carries the contract.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.uniprot_variant_evidence import UniProtVariantEvidence


class UniProtVariantEvidenceRows(SourceRelation[UniProtVariantEvidence]):
    options = SourceRelationOptions(
        name="uniprot_variant_evidence_rows",
        contract=Omitted,
    )

    datasource_id: Field[str] = field(
        name="datasourceId",
        definition=FieldDefinition(
            value=(
                "The datasource label the file states for the row; every "
                "stated row carries the same label."
            ),
            null_meaning="The file states no datasource label for this row.",
        ),
        meaning=Omitted,
    )
    datatype_id: Field[str] = field(
        name="datatypeId",
        definition=FieldDefinition(
            value=(
                "The datatype the file states for the row; every stated row "
                "carries the same datatype."
            ),
            null_meaning="The file states no datatype for this row.",
        ),
        meaning=Omitted,
    )
    confidence: Field[str] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The confidence category the curation states for the "
                "statement: 'high' or 'medium'."
            ),
            null_meaning=(
                "The curation states no confidence category for this row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source: Field[str] = field(
        name="diseaseFromSource",
        definition=FieldDefinition(
            value="The disease label the curation states for the statement.",
            null_meaning=(
                "The curation states no disease label for this row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source_id: Field[str] = field(
        name="diseaseFromSourceId",
        definition=FieldDefinition(
            value=(
                "The disease identifier the curation states as its own "
                "source identifier."
            ),
            null_meaning=(
                "The curation states no source disease identifier for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id: Field[str] = field(
        name="diseaseFromSourceMappedId",
        definition=FieldDefinition(
            value=(
                "The mapped MONDO disease identifier the file states for "
                "the statement."
            ),
            null_meaning=(
                "The file states no mapped MONDO identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    literature: Field[Array[str]] = field(
        name="literature",
        definition=FieldDefinition(
            value=(
                "The publication identifiers the curation cites for the "
                "statement, as its own list."
            ),
            null_meaning=(
                "The curation cites no publication for this row."
            ),
        ),
        meaning=Omitted,
    )
    target_from_source_id: Field[str] = field(
        name="targetFromSourceId",
        definition=FieldDefinition(
            value=(
                "The UniProt accession the curation states for the target "
                "protein."
            ),
            null_meaning=(
                "The curation states no target accession for this row."
            ),
        ),
        meaning=Omitted,
    )
    target_modulation: Field[str] = field(
        name="targetModulation",
        definition=FieldDefinition(
            value=(
                "The target modulation the curation states for the "
                "statement; every stated row carries the same value."
            ),
            null_meaning=(
                "The curation states no target modulation for this row."
            ),
        ),
        meaning=Omitted,
    )
    variant_id: Field[str] = field(
        name="variantId",
        definition=FieldDefinition(
            value=(
                "The variant identifier the file states as the coordinate "
                "composition: chromosome, position, reference and alternate "
                "allele joined by underscores."
            ),
            null_meaning=(
                "The file states no coordinate composition for this row."
            ),
        ),
        meaning=Omitted,
    )
    variant_rs_id: Field[str] = field(
        name="variantRsId",
        definition=FieldDefinition(
            value="The variant's dbSNP rs identifier when stated.",
            null_meaning="The file states no rs identifier for this row.",
        ),
        meaning=Omitted,
    )