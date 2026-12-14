"""The platform's homologue index: the Compara pairs anchored on human genes."""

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
    Operation,
    Omitted,
    Purpose,
    Selection,
    computed_field,
    value_expression,
)

from project.modules.anchor_human_pairs import anchor_human_pairs
from project.relation.derived.canonical_chromosome_gene.relation import (
    CanonicalChromosomeGene,
)
from project.relation.source.compara_homology_rows import ComparaHomologyRows

join_pair: Operation[
    [Selection[str], Selection[str], Selection[str]],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])

anchored_rows = (
    ComparaHomologyRows.row_source()
    .custom_op(anchor_human_pairs)
    .where(
        lambda pair: pair.homologue_species.equals("homo_sapiens")
        .or_(pair.homologue_species.equals("pan_troglodytes"))
        .or_(pair.homologue_species.equals("macaca_mulatta"))
        .or_(pair.homologue_species.equals("mus_musculus"))
        .or_(pair.homologue_species.equals("rattus_norvegicus"))
        .or_(pair.homologue_species.equals("oryctolagus_cuniculus"))
        .or_(pair.homologue_species.equals("cavia_porcellus"))
        .or_(pair.homologue_species.equals("canis_lupus_familiaris"))
        .or_(pair.homologue_species.equals("sus_scrofa"))
        .or_(pair.homologue_species.equals("xenopus_tropicalis"))
        .or_(pair.homologue_species.equals("danio_rerio"))
        .or_(pair.homologue_species.equals("drosophila_melanogaster"))
        .or_(pair.homologue_species.equals("caenorhabditis_elegans")),
    )
)

homology_rows = anchored_rows.join(
    CanonicalChromosomeGene.row_source(),
    on=lambda pair, gene: (pair.query_gene, gene.stable_id),
    how="inner",
)


class HomologyPairs(DerivedRelation(homology_rows)):
    options = DerivedRelationOptions(
        name="homology_pairs",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per homology pair the pinned Compara tables "
                    "state for a gene of the platform's gene universe, "
                    "anchored on the human gene"
                ),
                identity=("pair",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's homologue index: for every human "
                    "gene of the platform's gene universe, the homologue "
                    "pairs the pinned Ensembl Compara tables state — the "
                    "human gene as query, the homologue named by the "
                    "accession the table states, with the homology type, "
                    "the high-confidence flag and the identity percentages "
                    "the tables state.",
                    limitations=(
                        Limitation(
                            "The release resolves each homologue's symbol "
                            "through a coalesce chain that ends in the "
                            "human query gene's approved symbol when the "
                            "homologue is not itself a target — so a "
                            "homologue in a species without a core dump "
                            "silently inherits the human query's symbol. "
                            "This index publishes no symbol: the homologue "
                            "is named by the Ensembl accession the table "
                            "states, and the release's query-symbol "
                            "fallback is stated, not reproduced."
                        ),
                        Limitation(
                            "The release publishes a priority score that is "
                            "a positional index into a hardcoded species "
                            "order, not a biological score, while its model "
                            "calls it a priority score; this index states "
                            "no priority."
                        ),
                        Limitation(
                            "The homologue species is restricted to the "
                            "thirteen species the HGNC ortholog whitelist "
                            "names — the release's own scope, applied here "
                            "as a declared filter. The human tables also "
                            "state pairs against species outside the "
                            "whitelist; those pairs are outside the index."
                        ),
                        Limitation(
                            "The universe is the platform's gene universe "
                            "(the canonical-chromosome genes), not "
                            "Ensembl's: 'for each target' means for each "
                            "platform target. A homologue gene outside the "
                            "universe is stated as an accession, not as a "
                            "record."
                        ),
                        Limitation(
                            "The high-confidence flag is the string the "
                            "tables state ('1', '0' or 'NULL'), not the "
                            "boolean the release's model declares; the "
                            "26.12 parquet carries the strings. The index "
                            "states the file's spelling."
                        ),
                        Limitation(
                            "Paralogues stand beside orthologues: the "
                            "dataset's description says homologue or "
                            "ortholog, but the row set also carries "
                            "other_paralog and within_species_paralog, and "
                            "human-human paralogues are anchored in both "
                            "directions — each gene states the other — so "
                            "the index asserts a relationship the tables "
                            "compute, not a curated orthology decision."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one homology pair for one human gene of "
                        "the gene universe; the pair's two genes are "
                        "Ensembl stable identifiers the tables state, and "
                        "no two rows share the same pair."
                    ),
                ),
            ),
        ),
    )

    pair = computed_field(
        homology_rows.shape.left.extract(lambda pair: pair.query_gene).apply(
            join_pair,
            value_expression("|"),
            homology_rows.shape.left.extract(lambda pair: pair.homologue_gene),
        ),
        definition=FieldDefinition(
            "The declared pair key: the query gene's and the homologue "
            "gene's Ensembl stable identifiers joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    query_gene = computed_field(
        homology_rows.shape.left.extract(lambda pair: pair.query_gene),
        definition=FieldDefinition(
            "The human gene's Ensembl stable identifier.",
        ),
        meaning=Omitted,
    )
    homologue_gene = computed_field(
        homology_rows.shape.left.extract(lambda pair: pair.homologue_gene),
        definition=FieldDefinition(
            "The homologue gene's Ensembl stable identifier.",
        ),
        meaning=Omitted,
    )
    homology_type = computed_field(
        homology_rows.shape.left.extract(lambda pair: pair.homology_type),
        definition=FieldDefinition(
            "The type of homology relationship the table states.",
        ),
        meaning=Omitted,
    )
    homologue_species = computed_field(
        homology_rows.shape.left.extract(
            lambda pair: pair.homologue_species,
        ),
        definition=FieldDefinition(
            "The homologue gene's species as the table names it.",
        ),
        meaning=Omitted,
    )
    is_high_confidence = computed_field(
        homology_rows.shape.left.extract(
            lambda pair: pair.is_high_confidence,
        ),
        definition=FieldDefinition(
            "The high-confidence flag as the table states it.",
        ),
        meaning=Omitted,
    )
    query_percentage_identity = computed_field(
        homology_rows.shape.left.extract(
            lambda pair: pair.query_percentage_identity,
        ),
        definition=FieldDefinition(
            "The identity percentage of the query gene in the homologue.",
        ),
        meaning=Omitted,
    )
    target_percentage_identity = computed_field(
        homology_rows.shape.left.extract(
            lambda pair: pair.target_percentage_identity,
        ),
        definition=FieldDefinition(
            "The identity percentage of the homologue in the query gene.",
        ),
        meaning=Omitted,
    )