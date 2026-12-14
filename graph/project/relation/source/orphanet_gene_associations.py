"""The disorder-gene associations the pinned Orphanet document states.

The document states no row identifier for an association, so this relation
states no contract; the evidence relation that declares the composition it
keys on carries the contract. The gene's synonyms and external references stay
nested lists, as the document nests them.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.orphanet import Orphanet


class OrphanetSynonym(Struct):
    lang: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The language the document states for the synonym, as its "
                "own language tag."
            ),
            null_meaning=(
                "The document states no language tag for this synonym."
            ),
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition(
            value="The synonym text the document states for the gene.",
            null_meaning=(
                "The document states no synonym text for this entry."
            ),
        ),
        meaning=Omitted,
    )


class OrphanetExternalReference(Struct):
    id: Field[int] = field(
        definition=FieldDefinition(
            value=(
                "The document's internal identifier for the cross-reference "
                "entry — the document's own key, not a platform identity."
            ),
            null_meaning=(
                "The document states no internal identifier for this "
                "cross-reference."
            ),
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The vocabulary or registry the cross-reference names as its "
                "source — Ensembl, HGNC, OMIM, ClinVar and the like."
            ),
            null_meaning=(
                "The document states no source for this cross-reference."
            ),
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The identifier the cross-reference states in its source — "
                "for an Ensembl source, the gene's Ensembl identifier."
            ),
            null_meaning=(
                "The document states no reference for this cross-reference."
            ),
        ),
        meaning=Omitted,
    )


class OrphanetGeneAssociations(SourceRelation[Orphanet]):
    options = SourceRelationOptions(
        name="orphanet_gene_associations",
        contract=Omitted,
    )

    disorder_id: Field[int] = field(
        definition=FieldDefinition(
            value=(
                "The document's internal identifier for the disorder the "
                "association sits in — the document's own key."
            ),
            null_meaning=(
                "The document states no internal identifier for this "
                "disorder."
            ),
        ),
        meaning=Omitted,
    )
    orpha_code: Field[str] = field(
        definition=FieldDefinition(
            value="The Orphanet code the document states for the disorder.",
            null_meaning=(
                "The document states no OrphaCode for this disorder."
            ),
        ),
        meaning=Omitted,
    )
    disorder_name: Field[str] = field(
        definition=FieldDefinition(
            value="The name the document states for the disorder.",
            null_meaning=(
                "The document states no name for this disorder."
            ),
        ),
        meaning=Omitted,
    )
    gene_id: Field[int] = field(
        definition=FieldDefinition(
            value=(
                "The document's internal identifier for the gene the "
                "association states — the document's own key."
            ),
            null_meaning=(
                "The document states no internal identifier for this gene."
            ),
        ),
        meaning=Omitted,
    )
    gene_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The gene description the document states for the gene — its "
                "full name, not its symbol."
            ),
            null_meaning=(
                "The document states no gene description for this gene."
            ),
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=FieldDefinition(
            value="The gene symbol the document states for the gene.",
            null_meaning=(
                "The document states no gene symbol for this gene."
            ),
        ),
        meaning=Omitted,
    )
    gene_synonyms: Field[Array[OrphanetSynonym]] = field(
        definition=FieldDefinition(
            value=(
                "The synonyms the document states for the gene, each with the "
                "language tag it states; an empty list where the gene states "
                "no synonym."
            ),
            null_meaning=(
                "The document states no synonym list for this gene."
            ),
        ),
        meaning=Omitted,
    )
    gene_external_references: Field[Array[OrphanetExternalReference]] = field(
        definition=FieldDefinition(
            value=(
                "The external references the document states for the gene, "
                "each naming its source registry and the identifier it states "
                "there — including the Ensembl cross-reference; an empty list "
                "where the gene states none."
            ),
            null_meaning=(
                "The document states no external-reference list for this gene."
            ),
        ),
        meaning=Omitted,
    )
    association_type_id: Field[int] = field(
        definition=FieldDefinition(
            value=(
                "The document's internal identifier for the association type "
                "— the document's own key."
            ),
            null_meaning=(
                "The document states no internal identifier for this "
                "association type."
            ),
        ),
        meaning=Omitted,
    )
    association_type_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The association type the document states for the "
                "gene-disease pair, in Orphanet's own vocabulary."
            ),
            null_meaning=(
                "The document states no association type for this pair."
            ),
        ),
        meaning=Omitted,
    )
    association_status_id: Field[int] = field(
        definition=FieldDefinition(
            value=(
                "The document's internal identifier for the association "
                "status — the document's own key."
            ),
            null_meaning=(
                "The document states no internal identifier for this "
                "association status."
            ),
        ),
        meaning=Omitted,
    )
    association_status_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The association status the document states for the pair — "
                "'Assessed' or 'Not yet assessed'."
            ),
            null_meaning=(
                "The document states no association status for this pair."
            ),
        ),
        meaning=Omitted,
    )
    source_of_validation: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The validation source the document states for the "
                "association, as its own text — typically a PubMed "
                "identifier."
            ),
            null_meaning=(
                "The document states no validation source for this "
                "association."
            ),
        ),
        meaning=Omitted,
    )
