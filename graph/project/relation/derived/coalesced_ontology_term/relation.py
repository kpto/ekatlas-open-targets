"""The terms that survive same-label resolution."""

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

from project.relation.derived.xref_resolved_ontology_term.relation import (
    XrefResolvedOntologyTerm,
)

coalesced_rows = XrefResolvedOntologyTerm.row_source().where(
    lambda resolved: resolved.superseded.not_()
)


class CoalescedOntologyTerm(DerivedRelation(coalesced_rows)):
    options = DerivedRelationOptions(
        name="coalesced_ontology_term",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per term that neither a same-label collision "
                    "nor a cross-reference equivalence supersedes"
                ),
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the terms the pinned disease and phenotype "
                    "ontology resolves to once same-label collisions and "
                    "cross-reference equivalence are settled: the namespace's "
                    "material, one term per row, named by its CURIE.",
                    limitations=(
                        Limitation(
                            "The resolution omits the reference's hierarchy "
                            "guards; ten terms the reference protects are "
                            "superseded here, as the resolution relation "
                            "states. The namespace asserts no term the "
                            "reference drops, but it is not yet complete "
                            "against it."
                        ),
                        Limitation(
                            "Membership states that a term stands in the "
                            "namespace; it asserts nothing about the term's "
                            "clinical scope, granularity or currency."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one surviving CURIE; no two rows share a "
                        "label with another row's survivor, and no group of "
                        "cross-reference equivalents bridges two terms of "
                        "one ontology.",
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        coalesced_rows.shape.term,
        definition=FieldDefinition("The term's CURIE."),
        meaning=Omitted,
    )
    url = computed_field(
        coalesced_rows.shape.url,
        definition=FieldDefinition("The term's full URL."),
        meaning=Omitted,
    )
    label = computed_field(
        coalesced_rows.shape.label,
        definition=FieldDefinition("The term's label as the graph states it."),
        meaning=Omitted,
    )