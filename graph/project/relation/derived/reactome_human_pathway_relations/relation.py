"""The directly-stated human parent-child pathway relations."""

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

from project.relation.source.reactome_pathways import ReactomePathways
from project.relation.source.reactome_pathway_relations import (
    ReactomePathwayRelations,
)

human_pathway_rows = ReactomePathways.row_source().where(
    lambda pathway: pathway.species.alter_rows().drop_null()
    .equals("Homo sapiens")
)

relation_rows = ReactomePathwayRelations.row_source().join(
    human_pathway_rows,
    on=lambda relation, pathway: (
        relation.parent_pathway_id,
        pathway.pathway_id,
    ),
    how="inner",
)


class ReactomeHumanPathwayRelations(DerivedRelation(relation_rows)):
    options = DerivedRelationOptions(
        name="reactome_human_pathway_relations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per stated parent-child relation whose parent is "
                    "a human pathway"
                ),
                identity=("parent_pathway_id", "child_pathway_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the directly-stated human pathway hierarchy: every "
                    "parent-child relation the pinned file states whose parent "
                    "is a human pathway, so each child pathway is linked to "
                    "the parent it sits beneath.",
                    limitations=(
                        Limitation(
                            "The relation file states same-species pairs, so a "
                            "relation whose parent is a human pathway has a "
                            "human child; scoping to human parents states "
                            "exactly the human relations and neither invents "
                            "nor drops a pair the file states."
                        ),
                        Limitation(
                            "These are the directly-stated parent-child pairs; "
                            "the release's computed hierarchy — ancestors, "
                            "descendants, transitive root-to-pathway paths and "
                            "the cycle-breaking that makes them possible — is "
                            "a separate derivation this relation does not "
                            "perform."
                        ),
                        Limitation(
                            "The file states no row identifier for a relation "
                            "and no property of a pair beyond the two "
                            "identifiers; the pair names the relation, and "
                            "nothing here carries a relation type, weight or "
                            "date."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one stated parent-child relation whose "
                        "parent is a human pathway; the parent and child "
                        "identifiers name it, and no two rows share one pair."
                    ),
                ),
            ),
        ),
    )

    parent_pathway_id = computed_field(
        relation_rows.shape.left.extract(
            lambda relation: relation.parent_pathway_id,
        ),
        definition=FieldDefinition(
            "The identifier of the parent pathway the file states for the "
            "relation.",
        ),
        meaning=Omitted,
    )
    child_pathway_id = computed_field(
        relation_rows.shape.left.extract(
            lambda relation: relation.child_pathway_id,
        ),
        definition=FieldDefinition(
            "The identifier of the child pathway the file states for the "
            "relation.",
        ),
        meaning=Omitted,
    )
