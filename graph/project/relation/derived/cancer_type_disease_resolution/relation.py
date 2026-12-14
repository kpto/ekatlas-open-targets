"""The disease identities the curated cancer-type mapping resolves to."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.coalesced_ontology_term.relation import (
    CoalescedOntologyTerm,
)
from project.relation.source.cancer_type_disease_mappings import (
    CancerTypeDiseaseMappings,
)

resolution_rows = CancerTypeDiseaseMappings.row_source().join(
    CoalescedOntologyTerm.row_source(),
    on=lambda mapping, term: (
        mapping.efo_id.alter_rows().drop_null(),
        term.term,
    ),
    how="inner",
)


class CancerTypeDiseaseResolution(DerivedRelation(resolution_rows)):
    options = DerivedRelationOptions(
        name="cancer_type_disease_resolution",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per cancer type acronym the curated mapping "
                    "resolves within the disease namespace"
                ),
                identity=("cancer_type",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the disease identities the curated cancer-type "
                    "mapping resolves to: every cancer type acronym the "
                    "pinned mapping states and the disease CURIE it maps "
                    "the acronym to, among the terms the pinned disease "
                    "namespace keeps.",
                    limitations=(
                        Limitation(
                            "The mapping states no acronym beyond the ones "
                            "it lists; the pinned compendium states 19 "
                            "acronyms the mapping omits, and their evidence "
                            "rows resolve to no disease here."
                        ),
                        Limitation(
                            "A mapped CURIE the namespace supersedes or "
                            "lacks resolves to nothing here; the namespace "
                            "is the scope, not the mapping's content."
                        ),
                        Limitation(
                            "The mapping is the consortium's curation: a "
                            "resolved CURIE states what the curation maps, "
                            "not an ontology's own assertion that the "
                            "acronym denotes that term."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one cancer type acronym naming one "
                        "namespace disease CURIE; no two rows state one "
                        "acronym."
                    ),
                ),
            ),
        ),
    )

    cancer_type = computed_field(
        resolution_rows.shape.left.extract(
            lambda mapping: mapping.cancer_type_acronym,
        ).alter_rows().drop_null(),
        definition=FieldDefinition(
            "The cancer type acronym the curated mapping states.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        resolution_rows.shape.right.extract(
            lambda term: term.term,
        ),
        definition=FieldDefinition(
            "The disease CURIE the mapping maps the acronym to, among the "
            "namespace's surviving terms.",
        ),
        meaning=Omitted,
    )
