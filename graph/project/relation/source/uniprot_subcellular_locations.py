"""The UniProt subcellular-location terms the pinned file states."""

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

from project.asset.target_prioritisation_inputs import (
    TargetPrioritisationInputs,
)


class UniprotSubcellularLocations(SourceRelation[TargetPrioritisationInputs]):
    options = SourceRelationOptions(
        name="uniprot_subcellular_locations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per subcellular-location term the pinned file "
                    "states"
                ),
                identity=("Subcellular location ID",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the subcellular-location vocabulary the pinned "
                    "UniProt file gives: for every location term it carries, "
                    "the name, category, gene-ontology links and the part-of "
                    "and is-a links the file states.",
                    limitations=(
                        Limitation(
                            "The file states no target key: every term is "
                            "vocabulary content, and no per-target location "
                            "attribution is derivable from the file.",
                        ),
                        Limitation(
                            "The gene-ontology, part-of and is-a links are "
                            "the file's own free text; no link is resolved "
                            "to an ontology term here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one location term; no two rows share a "
                        "location identifier."
                    ),
                ),
            ),
        ),
    )

    location_term_id: Field[str] = field(
        name="Subcellular location ID",
        definition=FieldDefinition(
            value=(
                "The UniProt subcellular-location (SL) term identifier the "
                "file states for the term."
            ),
            null_meaning=(
                "The file states no location identifier for this term."
            ),
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        name="Name",
        definition=FieldDefinition(
            value=(
                "The name the file states for the location term, in the "
                "file's own words."
            ),
            null_meaning="The file states no name for this term.",
        ),
        meaning=Omitted,
    )
    category: Field[str] = field(
        name="Category",
        definition=FieldDefinition(
            value=(
                "The category the file states for the location term, in the "
                "file's own vocabulary."
            ),
            null_meaning="The file states no category for this term.",
        ),
        meaning=Omitted,
    )
    gene_ontologies: Field[str] = field(
        name="Gene Ontologies",
        definition=FieldDefinition(
            value=(
                "The gene-ontology link the file states for the location "
                "term, in the file's own free-text form."
            ),
            null_meaning=(
                "The file states no gene-ontology link for this term."
            ),
        ),
        meaning=Omitted,
    )
    is_part_of: Field[str] = field(
        name="Is part of",
        definition=FieldDefinition(
            value=(
                "The part-of link the file states for the location term, in "
                "the file's own free-text form."
            ),
            null_meaning=(
                "The file states no part-of link for this term."
            ),
        ),
        meaning=Omitted,
    )
    is_a: Field[str] = field(
        name="Is a",
        definition=FieldDefinition(
            value=(
                "The is-a link the file states for the location term, in "
                "the file's own free-text form."
            ),
            null_meaning="The file states no is-a link for this term.",
        ),
        meaning=Omitted,
    )
