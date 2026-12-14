"""The platform's phenotype-term index: the terms the pinned HPO export keeps."""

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

from project.relation.derived.disease_hpo_term._stage import hp_full_rows


class DiseaseHpoTerm(DerivedRelation(hp_full_rows)):
    options = DerivedRelationOptions(
        name="disease_hpo_term",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per class term the pinned HPO full export "
                    "states and does not obsolete"
                ),
                identity=("term",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's phenotype-term index: every class "
                    "term the pinned HPO full export keeps — the Human "
                    "Phenotype Ontology and the ontologies HPO imports — "
                    "with the name, definition, cross-references, parents "
                    "and alternative identifiers the export states, keyed "
                    "by the underscore CURIE the term's URL carries.",
                    limitations=(
                        Limitation(
                            "The release names this dataset the HPO subset, "
                            "but the pinned export embeds the ontologies "
                            "HPO imports — Uberon, GO, CHEBI, CL, PATO, "
                            "PR, MPATH, NBO, HsapDv and RO terms stand "
                            "among its nodes — and nothing filters to HP. "
                            "The index states the export's full scope; the "
                            "dataset's name understates it, and this slice "
                            "states the divergence rather than reproducing "
                            "the name as a scope."
                        ),
                        Limitation(
                            "The alternative identifiers are the values of "
                            "the export's hasAlternativeId property, in the "
                            "release's underscore spelling. The release "
                            "renames them 'obsoleteTerms' and downstream "
                            "datasets trust them as obsolete-term pointers "
                            "for term replacement; an alternative "
                            "identifier is not, per the source, an obsolete "
                            "term. This index states the property's values "
                            "under their own name."
                        ),
                        Limitation(
                            "The parents are the is_a edges only: the "
                            "export states other relations (part-of, "
                            "relationships) and the index drops them from "
                            "the parent list, as the release does, without "
                            "the release's silence."
                        ),
                        Limitation(
                            "The index names terms in the underscore "
                            "dialect (HP_0000001); HPO's canonical form is "
                            "the colon dialect (HP:0000001). The two are "
                            "one namespace in two spellings, and the "
                            "release's phenotype join depends on the "
                            "underscore one."
                        ),
                        Limitation(
                            "The index states direct parents only: no "
                            "ancestor or descendant closure is computed "
                            "here, and a term's absence from the index "
                            "states that the export obsoleted it or typed "
                            "it a property — nothing about its currency or "
                            "clinical scope."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one non-obsoleted class of the pinned "
                        "export; its CURIE is the URL's last segment in "
                        "underscore form, and its parents are the is_a "
                        "targets the export states for it."
                    ),
                ),
            ),
        ),
    )

    term = computed_field(
        hp_full_rows.shape.left.extract(lambda core: core.term),
        definition=FieldDefinition("The term's underscore CURIE."),
        meaning=Omitted,
    )
    name = computed_field(
        hp_full_rows.shape.left.extract(lambda core: core.name),
        definition=FieldDefinition(
            "The term's label as the export states it.",
        ),
        meaning=Omitted,
    )
    description = computed_field(
        hp_full_rows.shape.left.extract(lambda core: core.description),
        definition=FieldDefinition(
            "The definition text the export states, when it states one.",
        ),
        meaning=Omitted,
    )
    db_xrefs = computed_field(
        hp_full_rows.shape.left.extract(lambda core: core.db_xrefs),
        definition=FieldDefinition(
            "The term's cross-reference values, deduplicated.",
        ),
        meaning=Omitted,
    )
    parents = computed_field(
        hp_full_rows.shape.right.extract(lambda parents: parents.values),
        definition=FieldDefinition(
            "The is_a targets the export states for the term, when it "
            "states any; absent otherwise.",
        ),
        meaning=Omitted,
    )
    alternative_ids = computed_field(
        hp_full_rows.shape.left.extract(lambda core: core.alternative_ids),
        definition=FieldDefinition(
            "The hasAlternativeId values the export states for the term, "
            "in underscore form; the empty list where none are stated.",
        ),
        meaning=Omitted,
    )