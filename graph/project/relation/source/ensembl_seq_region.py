"""The sequence regions the pinned Ensembl human core dump states."""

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

from project.asset.ensembl_human_core import EnsemblHumanCore


class EnsemblSeqRegion(SourceRelation[EnsemblHumanCore]):
    options = SourceRelationOptions(
        name="ensembl_seq_region",
        contract=Contract(
            definition=Definition(
                grain="one row per sequence region in the Ensembl human core dump",
                identity=("seq_region_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the gene universe the places its genes lie: every "
                    "sequence region the pinned Ensembl human core database "
                    "states, with the name and length the dump gives it.",
                    limitations=(
                        Limitation(
                            "Region names span chromosomes, scaffolds and "
                            "patches alike; which names are canonical "
                            "chromosomes is not the source's claim."
                        ),
                        Limitation(
                            "Columns are positional in the dump's table "
                            "order; the decoder assigns the declared names by "
                            "position, and the dump's null is backslash-N."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The dump states one row per internal sequence-region "
                        "identifier; a name is unique within a coordinate "
                        "system, not across the dump."
                    ),
                ),
            ),
        ),
    )

    seq_region_id: Field[int] = field(
        definition=FieldDefinition("The dump's internal sequence-region identifier."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition("The sequence region's name."),
        meaning=Omitted,
    )
    coord_system_id: Field[int] = field(
        definition=FieldDefinition("The coordinate system the region belongs to."),
        meaning=Omitted,
    )
    length: Field[int] = field(
        definition=FieldDefinition("The region's length in bases."),
        meaning=Omitted,
    )