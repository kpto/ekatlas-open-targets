"""The Orphanet document's disorder-gene association evidence slice."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.source.orphanet_gene_associations import (
    OrphanetGeneAssociations,
)

rows = OrphanetGeneAssociations.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class OrphanetEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="orphanet_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per disorder-gene association the pinned "
                    "Orphanet document states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Orphanet disorder-gene associations: every "
                    "association the pinned document states — the disorder, "
                    "the gene it is associated with, the association type, "
                    "status and validation source the document gives — with "
                    "the gene's stated synonyms and external references kept "
                    "nested as the document nests them.",
                    limitations=(
                        Limitation(
                            "The document states no row identifier for an "
                            "association: the evidence key is the composition "
                            "this relation declares — the OrphaCode, gene "
                            "symbol, association type name and status name "
                            "joined by vertical bars — declared here, not an "
                            "accession the source states, and built from the "
                            "document's own stated labels, which are pinned to "
                            "this snapshot."
                        ),
                        Limitation(
                            "The relation states every association the "
                            "document contains, including the six association "
                            "types the release excludes (major susceptibility "
                            "factor, fusion gene, candidate gene tested, role "
                            "in the phenotype of, biomarker tested in, and "
                            "disease-causing somatic mutations) and the "
                            "associations whose gene states no Ensembl "
                            "cross-reference; scoping to the release's "
                            "published set is not performed here."
                        ),
                        Limitation(
                            "The gene's Ensembl identity is one of its stated "
                            "external references: selecting it — the release "
                            "takes the first ENSG cross-reference and drops "
                            "the others — is a derived decision not performed "
                            "here, and nothing here supplies a platform target "
                            "identity."
                        ),
                        Limitation(
                            "The status vocabulary states 'Not yet assessed' "
                            "alongside 'Assessed': the release maps status "
                            "onto a score that gives an unassessed pair half a "
                            "point, indistinguishable at any threshold from an "
                            "assessed one; that score policy is not declared "
                            "here, and this relation states no score."
                        ),
                        Limitation(
                            "The association type is stated in Orphanet's own "
                            "vocabulary: nothing here maps types onto "
                            "sequence-ontology consequences, and nothing here "
                            "asserts allele origins — the release hardcodes "
                            "germline-and-somatic origins on every row, "
                            "contradicting a source whose association type "
                            "usually says germline, and that invention is not "
                            "reproduced."
                        ),
                        Limitation(
                            "The disorder's context repeats on each of its "
                            "associations, as the document nests them; a "
                            "disorder with several stated genes appears once "
                            "per association."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one disorder-gene association the pinned "
                        "document states; no two rows share the OrphaCode, "
                        "gene symbol, association type name and status name "
                        "composition."
                    ),
                    Claim(
                        "The document states associations of every type and "
                        "both statuses, including the types and the unassessed "
                        "pairs the release scopes out or scores."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.orpha_code.apply(
            concat,
            value_expression("|"),
            rows.shape.gene_symbol,
            value_expression("|"),
            rows.shape.association_type_name,
            value_expression("|"),
            rows.shape.association_status_name,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the OrphaCode, gene symbol, "
            "association type name and status name joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    orpha_code = computed_field(
        rows.shape.orpha_code,
        definition=FieldDefinition(
            "The Orphanet code the document states for the disorder.",
        ),
        meaning=Omitted,
    )
    disorder_name = computed_field(
        rows.shape.disorder_name,
        definition=FieldDefinition(
            "The name the document states for the disorder.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.gene_symbol,
        definition=FieldDefinition(
            "The gene symbol the document states for the gene.",
        ),
        meaning=Omitted,
    )
    gene_name = computed_field(
        rows.shape.gene_name,
        definition=FieldDefinition(
            "The gene description the document states for the gene.",
        ),
        meaning=Omitted,
    )
    gene_synonyms = computed_field(
        rows.shape.gene_synonyms,
        definition=FieldDefinition(
            "The synonyms the document states for the gene, kept nested.",
        ),
        meaning=Omitted,
    )
    gene_external_references = computed_field(
        rows.shape.gene_external_references,
        definition=FieldDefinition(
            "The external references the document states for the gene, kept "
            "nested — including the Ensembl cross-reference.",
        ),
        meaning=Omitted,
    )
    association_type_name = computed_field(
        rows.shape.association_type_name,
        definition=FieldDefinition(
            "The association type the document states, in Orphanet's own "
            "vocabulary.",
        ),
        meaning=Omitted,
    )
    association_status_name = computed_field(
        rows.shape.association_status_name,
        definition=FieldDefinition(
            "The association status the document states for the pair.",
        ),
        meaning=Omitted,
    )
    source_of_validation = computed_field(
        rows.shape.source_of_validation,
        definition=FieldDefinition(
            "The validation source the document states for the association.",
        ),
        meaning=Omitted,
    )
