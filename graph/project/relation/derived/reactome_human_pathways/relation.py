"""The human Reactome pathway universe the platform's reactome scope covers."""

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

rows = ReactomePathways.row_source().where(
    lambda pathway: pathway.species.alter_rows().drop_null()
    .equals("Homo sapiens")
)


class ReactomeHumanPathways(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="reactome_human_pathways",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per human Reactome pathway the pinned file "
                    "states"
                ),
                identity=("pathway_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the human Reactome pathway universe: every "
                    "pathway the pinned file states for Homo sapiens, with "
                    "the name and species the file gives it, as the pathway "
                    "vocabulary the platform's reactome annotation covers.",
                    limitations=(
                        Limitation(
                            "The human scope is the release's decision, not "
                            "the file's: the file states every species it "
                            "covers, and scoping to 'Homo sapiens' is a string "
                            "equality on a human-readable name — identity by "
                            "name, which the file does not resolve."
                        ),
                        Limitation(
                            "The release computes a hierarchy over these "
                            "pathways — ancestors, descendants, children, "
                            "parents and the root-to-pathway paths — from the "
                            "relation file under a cycle-breaking policy; this "
                            "relation states the human pathway rows and "
                            "computes none of that hierarchy."
                        ),
                        Limitation(
                            "Neither file states a Reactome release version or "
                            "date, so the snapshot's vintage is not carried by "
                            "the pathway data."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one human Reactome pathway the pinned file "
                        "states; its pathway identifier names it."
                    ),
                ),
            ),
        ),
    )

    pathway_id = computed_field(
        rows.shape.pathway_id,
        definition=FieldDefinition(
            "The pathway identifier the file states, in Reactome's own "
            "'R-HSA-<n>' form for a human pathway.",
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        rows.shape.pathway_name,
        definition=FieldDefinition(
            "The pathway name the file states for the pathway.",
        ),
        meaning=Omitted,
    )
    species = computed_field(
        rows.shape.species,
        definition=FieldDefinition(
            "The species the file states for the pathway.",
        ),
        meaning=Omitted,
    )
