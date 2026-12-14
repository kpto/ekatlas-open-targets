"""The homology pairs the pinned Compara tables state."""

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

from project.asset.compara_homologies import ComparaHomologies


class ComparaHomologyRows(SourceRelation[ComparaHomologies]):
    options = SourceRelationOptions(
        name="compara_homology_rows",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per homology pair the pinned Compara tables "
                    "state"
                ),
                identity=(
                    "gene_stable_id",
                    "homology_gene_stable_id",
                    "homology_type",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the homology pairs the pinned Compara tables "
                    "compute, exactly as the tables state them: the raw "
                    "material of the platform's homologue index.",
                    limitations=(
                        Limitation(
                            "The tables state each pair from the query side "
                            "of the species' file; the same relationship "
                            "can be stated by two species' tables."
                        ),
                        Limitation(
                            "The identity percentages and the "
                            "high-confidence flag are the tables' own "
                            "values; the tables state no biological score "
                            "beyond them."
                        ),
                        Limitation(
                            "The high-confidence flag is stated as '1', '0' "
                            "or the string 'NULL', not as a boolean; an "
                            "identity cell the table leaves empty is the "
                            "absent value."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The tables state one row per computed homology "
                        "pair; the query gene, the homologue gene, their "
                        "species, the homology type and the identity "
                        "percentages are stated wherever the tables compute "
                        "the pair."
                    ),
                ),
            ),
        ),
    )

    gene_stable_id: Field[str] = field(
        definition=FieldDefinition(
            "The query gene's Ensembl stable identifier.",
        ),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=FieldDefinition(
            "The query gene's species as the table names it.",
        ),
        meaning=Omitted,
    )
    identity: Field[float] = field(
        definition=FieldDefinition(
            "The identity percentage of the query gene in the homologue.",
        ),
        meaning=Omitted,
    )
    homology_type: Field[str] = field(
        definition=FieldDefinition(
            "The type of homology relationship the table states.",
        ),
        meaning=Omitted,
    )
    homology_gene_stable_id: Field[str] = field(
        definition=FieldDefinition(
            "The homologue gene's Ensembl stable identifier.",
        ),
        meaning=Omitted,
    )
    homology_species: Field[str] = field(
        definition=FieldDefinition(
            "The homologue gene's species as the table names it.",
        ),
        meaning=Omitted,
    )
    homology_identity: Field[float] = field(
        definition=FieldDefinition(
            "The identity percentage of the homologue in the query gene.",
        ),
        meaning=Omitted,
    )
    is_high_confidence: Field[str] = field(
        definition=FieldDefinition(
            "The high-confidence flag as the table states it: '1', '0' or "
            "the string 'NULL'.",
        ),
        meaning=Omitted,
    )