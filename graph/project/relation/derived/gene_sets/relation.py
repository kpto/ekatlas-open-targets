"""The gene sets the platform's three pinned annotation sources jointly state."""

from ekatlas import (
    Array,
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

from project.relation.derived.gene_sets._stage import (
    gene_set_rows,
)


class GeneSets(DerivedRelation(gene_set_rows)):
    options = DerivedRelationOptions(
        name="gene_sets",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per term of one annotation regime with the "
                    "genes the regime's pinned annotation source annotates "
                    "to it within the platform's gene universe"
                ),
                identity=("source", "term_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's gene sets: every GO term, every "
                    "human Reactome pathway and every ChEMBL protein "
                    "class the pinned annotation sources annotate at least "
                    "one gene of the platform's gene universe to, with the "
                    "deduplicated genes each source's file or table "
                    "annotates to it.",
                    limitations=(
                        Limitation(
                            "The release's gene-set dataset holds, per "
                            "term, the targets annotated to the term or to "
                            "any of its descendants — an annotation-"
                            "propagation policy that exists in none of the "
                            "inputs; the sets here hold the genes the "
                            "files and tables state as annotated directly "
                            "to the term, and no propagation is "
                            "re-derived."
                        ),
                        Limitation(
                            "The release's ChEMBL third carries 714 "
                            "propagated rows over the release's target "
                            "universe, built from the dump's "
                            "protein-classification table through the "
                            "target dataset's target classes; this "
                            "relation's ChEMBL third states the 576 "
                            "classes the pinned dump's component-class "
                            "chain annotates genes to directly — no target "
                            "aggregation, no single-component policy, no "
                            "level flattening and no propagation are "
                            "re-derived, and the two are not reconciled."
                        ),
                        Limitation(
                            "The ChEMBL third resolves the dump's component "
                            "accessions through the accession resolution "
                            "the pinned Ensembl snapshot states; a "
                            "component whose accession resolves to no gene "
                            "of the universe annotates no class here."
                        ),
                        Limitation(
                            "The GO third resolves the annotation file's "
                            "UniProtKB accessions through the gene symbol "
                            "the file states and the pinned gene catalogue: "
                            "825,207 of the file's 827,451 non-negative "
                            "rows state a symbol the catalogue resolves "
                            "within the gene universe, and the remaining "
                            "2,244 rows resolve to no gene and drop; the "
                            "release resolves through its target universe's "
                            "UniProt cross-references instead, a different "
                            "path."
                        ),
                        Limitation(
                            "The GO third excludes the file's 1,289 "
                            "negative annotations — rows whose stated "
                            "relation carries a 'NOT|' prefix, stating the "
                            "absence of the relation — and carries every "
                            "evidence code the file states, graded or not."
                        ),
                        Limitation(
                            "The Reactome third scopes the file's rows to "
                            "the species the file names 'Homo sapiens' — "
                            "the release's human scope, an identity by name "
                            "the file does not resolve — and drops gene "
                            "identifiers that name no gene of the "
                            "canonical-chromosome universe, including "
                            "identifiers in another Ensembl scheme."
                        ),
                        Limitation(
                            "The release's dataset also carries each term's "
                            "label, its category and its parent identifiers "
                            "under three different hierarchy "
                            "implementations; this relation states set "
                            "membership only."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one term of one annotation regime with "
                        "the deduplicated genes the regime's pinned file "
                        "annotates to it; no two rows share the source and "
                        "term composition."
                    ),
                    Claim(
                        "Every stated gene is a gene of the platform's "
                        "canonical-chromosome universe."
                    ),
                ),
            ),
        ),
    )

    source = computed_field(
        gene_set_rows.shape.source,
        definition=FieldDefinition(
            "The annotation regime the term belongs to: the GO annotation "
            "file, the Reactome annotation export or the ChEMBL dump's "
            "protein classification.",
        ),
        meaning=Omitted,
    )
    term_id = computed_field(
        gene_set_rows.shape.term_id,
        definition=FieldDefinition(
            "The term identifier the regime's source states: a GO term "
            "accession, a Reactome pathway identifier or a ChEMBL "
            "protein-class identifier.",
        ),
        meaning=Omitted,
    )
    genes = computed_field(
        gene_set_rows.shape.genes,
        definition=FieldDefinition(
            "The deduplicated Ensembl gene accessions the regime's source "
            "annotates to the term within the platform's gene universe.",
        ),
        meaning=Omitted,
    )
