"""The gene-in-panel entries the pinned PanelApp gene list states.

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

from project.asset.panelapp_gene_list import PanelAppGeneList


class PanelAppGeneRows(SourceRelation[PanelAppGeneList]):
    options = SourceRelationOptions(
        name="panelapp_gene_list",
        contract=Omitted,
    )

    symbol: Field[str] = field(
        name="Symbol",
        definition=FieldDefinition(
            value="The gene symbol the file states for the entry.",
            null_meaning="The file states no gene symbol for this row.",
        ),
        meaning=Omitted,
    )
    panel_id: Field[int] = field(
        name="Panel Id",
        definition=FieldDefinition(
            value="The PanelApp panel identifier the file states for the entry.",
            null_meaning="The file states no panel identifier for this row.",
        ),
        meaning=Omitted,
    )
    panel_name: Field[str] = field(
        name="Panel Name",
        definition=FieldDefinition(
            value="The panel name the file states for the entry.",
            null_meaning="The file states no panel name for this row.",
        ),
        meaning=Omitted,
    )
    panel_version: Field[float] = field(
        name="Panel Version",
        definition=FieldDefinition(
            value="The panel version the file states for the entry.",
            null_meaning=(
                "The file states no panel version for this row."
            ),
        ),
        meaning=Omitted,
    )
    panel_status: Field[str] = field(
        name="Panel Status",
        definition=FieldDefinition(
            value="The panel status the file states for the entry.",
            null_meaning=(
                "The file states no panel status for this row."
            ),
        ),
        meaning=Omitted,
    )
    list_tier: Field[str] = field(
        name="List",
        definition=FieldDefinition(
            value=(
                "The evidence tier the file states for the gene in the "
                "panel: 'green', 'amber' or 'red'."
            ),
            null_meaning=(
                "The file states no evidence tier for this row."
            ),
        ),
        meaning=Omitted,
    )
    sources: Field[str] = field(
        name="Sources",
        definition=FieldDefinition(
            value=(
                "The evidence sources the file states for the entry, as one "
                "semicolon-joined text."
            ),
            null_meaning="The file states no evidence sources for this row.",
        ),
        meaning=Omitted,
    )
    mode_of_inheritance: Field[str] = field(
        name="Mode of inheritance",
        definition=FieldDefinition(
            value=(
                "The mode of inheritance the file states for the gene in "
                "the panel."
            ),
            null_meaning=(
                "The file states no mode of inheritance for this row."
            ),
        ),
        meaning=Omitted,
    )
    mode_of_pathogenicity: Field[str] = field(
        name="Mode of pathogenicity",
        definition=FieldDefinition(
            value=(
                "The mode of pathogenicity the file states for the gene in "
                "the panel."
            ),
            null_meaning=(
                "The file states no mode of pathogenicity for this row."
            ),
        ),
        meaning=Omitted,
    )
    ensembl_id_grch38: Field[str] = field(
        name="EnsemblId(GRch38)",
        definition=FieldDefinition(
            value=(
                "The gene's Ensembl identifier on GRCh38 when the file "
                "states one."
            ),
            null_meaning=(
                "The file states no GRCh38 Ensembl identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    hgnc: Field[str] = field(
        name="HGNC",
        definition=FieldDefinition(
            value="The gene's HGNC accession when the file states one.",
            null_meaning="The file states no HGNC accession for this row.",
        ),
        meaning=Omitted,
    )
    biotype: Field[str] = field(
        name="Biotype",
        definition=FieldDefinition(
            value="The gene biotype the file states for the entry.",
            null_meaning="The file states no biotype for this row.",
        ),
        meaning=Omitted,
    )
    phenotypes: Field[str] = field(
        name="Phenotypes",
        definition=FieldDefinition(
            value=(
                "The phenotypes the file states for the entry, as one "
                "semicolon-joined text."
            ),
            null_meaning="The file states no phenotype for this row.",
        ),
        meaning=Omitted,
    )
    panel_types: Field[str] = field(
        name="Panel Types",
        definition=FieldDefinition(
            value="The panel type the file states for the entry.",
            null_meaning="The file states no panel type for this row.",
        ),
        meaning=Omitted,
    )