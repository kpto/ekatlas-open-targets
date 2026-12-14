"""The disease identities the Gene2Phenotype entries' stated diseases resolve to."""

from typing import cast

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
    RowSource,
    computed_field,
)

from project.relation.derived.gene2phenotype_disease_resolution._stage import (
    IdRouteRows,
    LabelRouteRows,
)

resolution_rows = IdRouteRows.row_source().union(
    cast(
        RowSource[IdRouteRows],
        LabelRouteRows.row_source(),
    ),
).distinct()


class Gene2PhenotypeDiseaseResolution(DerivedRelation(resolution_rows)):
    options = DerivedRelationOptions(
        name="gene2phenotype_disease_resolution",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per Gene2Phenotype entry and disease CURIE its "
                    "stated disease resolves to, by either route"
                ),
                identity=("g2p_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the disease identities the Gene2Phenotype "
                    "entries' stated diseases resolve to: every entry and "
                    "disease CURIE pair its stated disease identifier or "
                    "its disease name resolves to, among the terms the "
                    "pinned disease namespace keeps.",
                    limitations=(
                        Limitation(
                            "The stated-identifier route queries the given "
                            "identifier lookup; its 642 misses state "
                            "identifiers the lookup does not key, and the "
                            "route states nothing about them. The label "
                            "route matches the surviving namespace's labels "
                            "exactly; its 2,198 misses state names the "
                            "namespace does not label."
                        ),
                        Limitation(
                            "The release's own label lookup resolves names "
                            "through a normalised synonym index, retrying "
                            "spelling variants; this slice does not re-run "
                            "that machinery, so a name resolving only "
                            "through a synonym or a spelling variant "
                            "resolves to nothing here."
                        ),
                        Limitation(
                            "An entry whose stated disease resolves to "
                            "several CURIEs contributes one row per CURIE; "
                            "the resolution states no ranking among them, "
                            "and no route marker beside a pair."
                        ),
                        Limitation(
                            "The resolution states identity only: a resolved "
                            "pair asserts nothing about the curation's "
                            "confidence, which the scoring relation states."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one entry and one disease CURIE its "
                        "stated disease resolves to; no two rows state one "
                        "entry and CURIE pair."
                    ),
                ),
            ),
        ),
    )

    g2p_id = computed_field(
        resolution_rows.shape.g2p_id,
        name="g2p_id",
        definition=FieldDefinition(
            "The Gene2Phenotype accession the curation states for the "
            "entry.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        resolution_rows.shape.disease_id,
        definition=FieldDefinition(
            "The disease CURIE the entry's stated disease resolves to, "
            "among the namespace's surviving terms.",
        ),
        meaning=Omitted,
    )
