"""The pair statements the pinned STRING detailed links file makes."""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.interaction_string import InteractionString


class StringLinksDetailed(SourceRelation[InteractionString]):
    options = SourceRelationOptions(
        name="string_links_detailed",
        contract=Omitted,
    )

    protein1: Field[str] = field(
        name="protein1",
        definition=FieldDefinition(
            value=(
                "The first protein of the pair, as the file states it: an "
                "Ensembl protein identifier carrying the 9606 species tag."
            ),
            null_meaning="The file states no first protein.",
        ),
        meaning=Omitted,
    )
    protein2: Field[str] = field(
        name="protein2",
        definition=FieldDefinition(
            value=(
                "The second protein of the pair, as the file states it: an "
                "Ensembl protein identifier carrying the 9606 species tag."
            ),
            null_meaning="The file states no second protein.",
        ),
        meaning=Omitted,
    )
    neighborhood: Field[int] = field(
        name="neighborhood",
        definition=FieldDefinition(
            value=(
                "The neighborhood channel score the file states for the "
                "pair; zero states no neighborhood evidence."
            ),
            null_meaning="The file states no neighborhood score.",
        ),
        meaning=Omitted,
    )
    fusion: Field[int] = field(
        name="fusion",
        definition=FieldDefinition(
            value=(
                "The fusion channel score the file states for the pair; "
                "zero states no fusion evidence."
            ),
            null_meaning="The file states no fusion score.",
        ),
        meaning=Omitted,
    )
    cooccurence: Field[int] = field(
        name="cooccurence",
        definition=FieldDefinition(
            value=(
                "The cooccurrence channel score the file states for the "
                "pair, in the file's own spelling; zero states no "
                "cooccurrence evidence."
            ),
            null_meaning="The file states no cooccurrence score.",
        ),
        meaning=Omitted,
    )
    coexpression: Field[int] = field(
        name="coexpression",
        definition=FieldDefinition(
            value=(
                "The coexpression channel score the file states for the "
                "pair; zero states no coexpression evidence."
            ),
            null_meaning="The file states no coexpression score.",
        ),
        meaning=Omitted,
    )
    experimental: Field[int] = field(
        name="experimental",
        definition=FieldDefinition(
            value=(
                "The experimental channel score the file states for the "
                "pair; zero states no experimental evidence."
            ),
            null_meaning="The file states no experimental score.",
        ),
        meaning=Omitted,
    )
    database: Field[int] = field(
        name="database",
        definition=FieldDefinition(
            value=(
                "The database channel score the file states for the pair; "
                "zero states no database evidence."
            ),
            null_meaning="The file states no database score.",
        ),
        meaning=Omitted,
    )
    textmining: Field[int] = field(
        name="textmining",
        definition=FieldDefinition(
            value=(
                "The textmining channel score the file states for the "
                "pair; zero states no textmining evidence."
            ),
            null_meaning="The file states no textmining score.",
        ),
        meaning=Omitted,
    )
    combined_score: Field[int] = field(
        name="combined_score",
        definition=FieldDefinition(
            value=(
                "The combined score the file states for the pair, on the "
                "file's own scale."
            ),
            null_meaning="The file states no combined score.",
        ),
        meaning=Omitted,
    )