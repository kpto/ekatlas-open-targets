"""The platform's biosample index: the merged terms of the three graphs."""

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

from project.relation.derived.biosample_index._stage import merged_rows


class BiosampleIndex(DerivedRelation(merged_rows)):
    options = DerivedRelationOptions(
        name="biosample_index",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct biosample identifier the three "
                    "pinned graphs state, merged in the release's order"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's biosample index: every tissue, "
                    "cell-type and cell-line term the pinned Cell Ontology, "
                    "Uberon and biosample EFO graphs state, merged into one "
                    "row per identifier — the entry a researcher follows "
                    "when evidence or a study names a biosample.",
                    limitations=(
                        Limitation(
                            "The index is not scoped to biosamples: the "
                            "three exports import GO, taxonomy, protein and "
                            "chemistry terms among their nodes, and the "
                            "merge keeps every node they state. "
                            "'Biosample' names the merge, not its scope."
                        ),
                        Limitation(
                            "EFO terms enter the index only under the cell "
                            "root CL_0000000, through is_a and part-of "
                            "ancestry in the EFO export's own hierarchy; "
                            "that hardcoded root is the index's only scope "
                            "decision, and the other two graphs are not "
                            "scoped at all."
                        ),
                        Limitation(
                            "Obsoleted terms remain index entries: the "
                            "merge states no deprecated flag and keeps "
                            "every node the graphs state, current or "
                            "obsolete."
                        ),
                        Limitation(
                            "The name can be an identifier: a node without "
                            "a label takes the identifier the graph states, "
                            "stripped of the release's two URL prefixes — "
                            "so a name field is sometimes an identifier, "
                            "and identifiers of other URL shapes remain "
                            "full URLs."
                        ),
                        Limitation(
                            "Scalar values take the first present value in "
                            "merge order — Uberon, then EFO, then the Cell "
                            "Ontology — so Uberon wins a name or "
                            "description shared with another graph; the "
                            "precedence is the release's, kept here and "
                            "surprising."
                        ),
                        Limitation(
                            "The index states identity, name, description, "
                            "cross-references and synonyms only. The "
                            "release additionally publishes each entry's "
                            "hierarchy closure — parents, children, "
                            "ancestors and descendants — and merges its "
                            "lists across the graphs; this index computes "
                            "no hierarchy and states none of those "
                            "columns."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one distinct biosample identifier; "
                        "scalar fields are the first value present in "
                        "merge order, and list fields are the "
                        "deduplicated union of every graph's list, the "
                        "empty list where no graph states values."
                    ),
                ),
            ),
        ),
    )

    id = computed_field(
        merged_rows.shape.id,
        definition=FieldDefinition(
            "The biosample identifier: the node URL with the release's two "
            "prefixes stripped.",
        ),
        meaning=Omitted,
    )
    name = computed_field(
        merged_rows.shape.name,
        definition=FieldDefinition(
            "The biosample name: the label the graphs state, or the "
            "identifier where no label is stated.",
        ),
        meaning=Omitted,
    )
    description = computed_field(
        merged_rows.shape.description,
        definition=FieldDefinition(
            "The definition text the graphs state, when they state one.",
        ),
        meaning=Omitted,
    )
    xrefs = computed_field(
        merged_rows.shape.xrefs,
        definition=FieldDefinition(
            "The cross-reference values the graphs state, deduplicated.",
        ),
        meaning=Omitted,
    )
    synonyms = computed_field(
        merged_rows.shape.synonyms,
        definition=FieldDefinition(
            "The synonym texts the graphs state, deduplicated.",
        ),
        meaning=Omitted,
    )