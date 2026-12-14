"""The screen entries the pinned CRISPRbrain metadata document states.

The document states no row identifier other than the screen name it states
as each entry's own key, so this relation states no contract; it is the
slice's statement of what the document contains.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.crispr_brain_screens import CrisprBrainScreens


class CrisprScreenMetadata(SourceRelation[CrisprBrainScreens]):
    options = SourceRelationOptions(
        name="crispr_screen_metadata",
        contract=Omitted,
    )

    screen_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The screen name the document states as this entry's own "
                "key: the decoder states the key per row; it is not a column "
                "inside the entry."
            ),
            null_meaning=(
                "The decoder states no screen name for this row; it fails "
                "rather than publish one."
            ),
        ),
        meaning=Omitted,
    )
    download_url: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The URL the entry states for its screen's hit-table download, "
                "with the screen name percent-encoded in it as the entry "
                "states it."
            ),
            null_meaning="The entry states no download URL.",
        ),
        meaning=Omitted,
    )
    hash_download_url: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The URL the entry states for its hit table's hash download."
            ),
            null_meaning="The entry states no hash download URL.",
        ),
        meaning=Omitted,
    )
    stated_screen_name: Field[str] = field(
        name="Screen Name",
        definition=FieldDefinition(
            value=(
                "The screen name the entry's own metadata states under "
                "'Screen Name' — measured, it equals the entry's key on every "
                "entry."
            ),
            null_meaning=(
                "The entry's metadata states no screen name. The measured "
                "document states one on every entry."
            ),
        ),
        meaning=Omitted,
    )
    screen_type: Field[str] = field(
        name="Screen Type",
        definition=FieldDefinition(
            value=(
                "The screen type the entry's metadata states under 'Screen "
                "Type'."
            ),
            null_meaning="The entry's metadata states no screen type.",
        ),
        meaning=Omitted,
    )
    cell_type: Field[str] = field(
        name="Cell Type",
        definition=FieldDefinition(
            value=(
                "The cell type the entry's metadata states under 'Cell Type' "
                "— the name as the document states it, not a resolved "
                "biosample identifier."
            ),
            null_meaning="The entry's metadata states no cell type.",
        ),
        meaning=Omitted,
    )
    genotype: Field[str] = field(
        name="Genotype",
        definition=FieldDefinition(
            value=(
                "The genotype the entry's metadata states under 'Genotype' — "
                "measured, 'WT' on 41 of the 54 entries; the rest state the "
                "line's own genotype."
            ),
            null_meaning="The entry's metadata states no genotype.",
        ),
        meaning=Omitted,
    )
    crispr_mode: Field[str] = field(
        name="CRISPR Mode",
        definition=FieldDefinition(
            value=(
                "The CRISPR mode the entry's metadata states under 'CRISPR "
                "Mode' — measured, CRISPRi, CRISPRa, CRISPRn and the "
                "inducible variants, as the document spells them."
            ),
            null_meaning="The entry's metadata states no CRISPR mode.",
        ),
        meaning=Omitted,
    )
    libraries_screened: Field[str] = field(
        name="Libraries Screened",
        definition=FieldDefinition(
            value=(
                "The library the entry's metadata states under 'Libraries "
                "Screened' — the library name as the document states it."
            ),
            null_meaning=(
                "The entry's metadata states no library screened."
            ),
        ),
        meaning=Omitted,
    )
    screen_method: Field[str] = field(
        name="Screen Method",
        definition=FieldDefinition(
            value=(
                "The screen method the entry's metadata states under 'Screen "
                "Method' — measured, the readout method name as the document "
                "states it."
            ),
            null_meaning="The entry's metadata states no screen method.",
        ),
        meaning=Omitted,
    )
    phenotype: Field[str] = field(
        name="Phenotype",
        definition=FieldDefinition(
            value=(
                "The phenotype the entry's metadata states under 'Phenotype' "
                "— the phenotype name as the document states it, not the "
                "numeric score the hit tables state under the same column "
                "name."
            ),
            null_meaning="The entry's metadata states no phenotype.",
        ),
        meaning=Omitted,
    )
    treatment: Field[str] = field(
        name="Treatment",
        definition=FieldDefinition(
            value=(
                "The treatment the entry's metadata states under 'Treatment' "
                "— measured, 'N/A' on 41 of the 54 entries."
            ),
            null_meaning="The entry's metadata states no treatment.",
        ),
        meaning=Omitted,
    )
    lab_institution: Field[str] = field(
        name="Lab (Institution)",
        definition=FieldDefinition(
            value=(
                "The lab the entry's metadata states under 'Lab "
                "(Institution)'."
            ),
            null_meaning="The entry's metadata states no lab.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        name="Reference",
        definition=FieldDefinition(
            value=(
                "The reference the entry's metadata states under 'Reference' "
                "— the citation label as the document states it, not a "
                "publication identifier."
            ),
            null_meaning="The entry's metadata states no reference.",
        ),
        meaning=Omitted,
    )
    link: Field[str] = field(
        name="Link",
        definition=FieldDefinition(
            value=(
                "The screen link the entry's metadata states under 'Link' — "
                "the CRISPRbrain page URL with the screen name percent-encoded "
                "in it as the document states it."
            ),
            null_meaning="The entry's metadata states no screen link.",
        ),
        meaning=Omitted,
    )
    pretty_name: Field[str] = field(
        name="Pretty Name",
        definition=FieldDefinition(
            value=(
                "The pretty name the entry's metadata states under 'Pretty "
                "Name' — measured, it equals the screen name on every entry."
            ),
            null_meaning="The entry's metadata states no pretty name.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        name="Description",
        definition=FieldDefinition(
            value=(
                "The screen description the entry's metadata states under "
                "'Description' — markdown prose as the document states it; "
                "the release's study-overview extraction is prose parsing "
                "this relation does not restate."
            ),
            null_meaning="The entry's metadata states no description.",
        ),
        meaning=Omitted,
    )
    reference_link: Field[str] = field(
        name="Reference Link",
        definition=FieldDefinition(
            value=(
                "The reference link the entry's metadata states under "
                "'Reference Link' — measured, a DOI URL on 37 of the 54 "
                "entries and another URL spelling on the rest."
            ),
            null_meaning="The entry's metadata states no reference link.",
        ),
        meaning=Omitted,
    )