"""The census statements the pinned cancer gene census archive states.

The archive states no row identity of its own, so this relation states no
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

from project.asset.cancer_gene_census import CancerGeneCensus


class CancerGeneCensusRows(SourceRelation[CancerGeneCensus]):
    options = SourceRelationOptions(
        name="cancer_gene_census_rows",
        contract=Omitted,
    )

    datatype_id: Field[str] = field(
        name="datatypeId",
        definition=FieldDefinition(
            value=(
                "The datatype the archive states for the statement; every "
                "stated row carries the same datatype."
            ),
            null_meaning="The archive states no datatype for this row.",
        ),
        meaning=Omitted,
    )
    study_id: Field[str] = field(
        name="studyId",
        definition=FieldDefinition(
            value=(
                "The study identifier the archive states for the statement, "
                "when it states one."
            ),
            null_meaning="The archive states no study identifier for this row.",
        ),
        meaning=Omitted,
    )
    datasource_id: Field[str] = field(
        name="datasourceId",
        definition=FieldDefinition(
            value=(
                "The datasource label the archive states for the statement; "
                "every stated row carries the same label."
            ),
            null_meaning="The archive states no datasource label for this row.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id: Field[str] = field(
        name="diseaseFromSourceMappedId",
        definition=FieldDefinition(
            value=(
                "The mapped MONDO disease identifier the archive states for "
                "the statement."
            ),
            null_meaning=(
                "The archive states no mapped MONDO identifier for this "
                "row."
            ),
        ),
        meaning=Omitted,
    )
    target_from_source_id: Field[str] = field(
        name="targetFromSourceId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the archive states for the "
                "statement."
            ),
            null_meaning="The archive states no gene identifier for this row.",
        ),
        meaning=Omitted,
    )
    resource_score: Field[float] = field(
        name="resourceScore",
        definition=FieldDefinition(
            value=(
                "The resource score the archive states for the statement, on "
                "the archive's own scale; the archive documents no provenance "
                "for it."
            ),
            null_meaning=(
                "The archive states no resource score for this row."
            ),
        ),
        meaning=Omitted,
    )
    literature: Field[Array[str]] = field(
        name="literature",
        definition=FieldDefinition(
            value=(
                "The publication identifiers the archive cites for the "
                "statement, as its own list."
            ),
            null_meaning=(
                "The archive cites no publication for this row."
            ),
        ),
        meaning=Omitted,
    )