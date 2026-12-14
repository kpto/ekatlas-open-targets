"""The curation entries the pinned skeletal panel file states.

The evidence relation that unions the seven panels carries the contract, so
this relation states no contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.gene2phenotype_panels import Gene2PhenotypePanels


class Gene2PhenotypeSkeletalPanel(SourceRelation[Gene2PhenotypePanels]):
    options = SourceRelationOptions(
        name="gene2phenotype_skeletal_panel",
        contract=Omitted,
    )

    g2p_id: Field[str] = field(
        name="g2p id",
        definition=FieldDefinition(
            value=(
                "The Gene2Phenotype accession the file states for the "
                "entry."
            ),
            null_meaning="The file states no accession for this row.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        name="gene symbol",
        definition=FieldDefinition(
            value="The gene symbol the curation states for the entry.",
            null_meaning="The curation states no gene symbol for this entry.",
        ),
        meaning=Omitted,
    )
    gene_mim: Field[int] = field(
        name="gene mim",
        definition=FieldDefinition(
            value="The gene's MIM number as the curation states it.",
            null_meaning="The curation states no gene MIM number for this entry.",
        ),
        meaning=Omitted,
    )
    disease_name: Field[str] = field(
        name="disease name",
        definition=FieldDefinition(
            value=(
                "The disease name the curation states for the entry, with "
                "any gene-specific qualifier the curator wrote."
            ),
            null_meaning="The curation states no disease name for this entry.",
        ),
        meaning=Omitted,
    )
    disease_mim: Field[int] = field(
        name="disease mim",
        definition=FieldDefinition(
            value="The disease's MIM number when the curation states one.",
            null_meaning=(
                "The curation states no disease MIM number for this entry."
            ),
        ),
        meaning=Omitted,
    )
    disease_mondo: Field[str] = field(
        name="disease MONDO",
        definition=FieldDefinition(
            value=(
                "The disease's MONDO identifier when the curation states "
                "one."
            ),
            null_meaning=(
                "The curation states no MONDO identifier for this entry."
            ),
        ),
        meaning=Omitted,
    )
    allelic_requirement: Field[str] = field(
        name="allelic requirement",
        definition=FieldDefinition(
            value=(
                "The allelic requirement the curation states for the "
                "gene-disease pair."
            ),
            null_meaning=(
                "The curation states no allelic requirement for this entry."
            ),
        ),
        meaning=Omitted,
    )
    confidence: Field[str] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The confidence category the curation states for the "
                "gene-disease pair."
            ),
            null_meaning=(
                "The curation states no confidence category for this entry."
            ),
        ),
        meaning=Omitted,
    )
    variant_consequence: Field[str] = field(
        name="variant consequence",
        definition=FieldDefinition(
            value=(
                "The variant consequences the curation states for the "
                "entry, as the file's own semicolon-joined text."
            ),
            null_meaning=(
                "The curation states no variant consequence for this entry."
            ),
        ),
        meaning=Omitted,
    )
    molecular_mechanism: Field[str] = field(
        name="molecular mechanism",
        definition=FieldDefinition(
            value="The molecular mechanism the curation states for the entry.",
            null_meaning=(
                "The curation states no molecular mechanism for this entry."
            ),
        ),
        meaning=Omitted,
    )
    panel: Field[str] = field(
        name="panel",
        definition=FieldDefinition(
            value=(
                "The panel(s) the file states the entry belongs to, as one "
                "semicolon-joined text."
            ),
            null_meaning="The file states no panel for this entry.",
        ),
        meaning=Omitted,
    )
    publications: Field[str] = field(
        name="publications",
        definition=FieldDefinition(
            value=(
                "The publications the curation cites for the entry, as the "
                "file's own text."
            ),
            null_meaning=(
                "The curation cites no publication for this entry."
            ),
        ),
        meaning=Omitted,
    )
