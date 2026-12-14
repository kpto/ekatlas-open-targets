"""Bind the rE2G candidate-link rows to the enhancer-gene record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.enhancer_to_gene.node import EnhancerToGeneNode
from project.relation.derived.encode_re2g_candidate_links.relation import (
    EncodeRe2gCandidateLinks,
)


enhancer_to_gene_binding = node_binding(
    target=EnhancerToGeneNode,
    rows=EncodeRe2gCandidateLinks.row_source(),
    bind=lambda row: NodeValues(
        build_key=(
            row.file_accession.alter_rows().drop_null()
            .append("|")
            .append(row.chromosome.alter_rows().drop_null())
            .append("|")
            .append(row.start.alter_rows().drop_null().to_string())
            .append("|")
            .append(row.end.alter_rows().drop_null().to_string())
            .append("|")
            .append(row.target_gene_ensembl_id.alter_rows().drop_null())
            .append("|")
            .append(row.target_gene_symbol.alter_rows().drop_null())
        ),
        properties=EnhancerToGeneNode(),
    ),
    name="encode_re2g_candidate_links_enhancer_to_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The encode_re2g_candidate_links relation fulfils the "
                "regulatory-link use as the platform's record of the "
                "rE2G release's candidate links: each in-bounds candidate "
                "link row supplies one record, keyed by the file "
                "accession, the interval and the gene the files state for "
                "it, covering the 49,621,622 links the pinned files "
                "state within the release's closed score bounds; a row "
                "missing any key component supplies no record.",
                limitations=(
                    Limitation(
                        "The 49,621,622 records exceed the published "
                        "reference dataset's 48,799,585 rows by the "
                        "822,037 in-bounds links the release additionally "
                        "excludes for unresolvable gene, biosample or "
                        "interval type; those policies are not restated "
                        "here, so the record set is a superset of the "
                        "published rows — measured: every published row "
                        "matches an in-bounds pinned-file row on file "
                        "accession, interval, gene and interval type, "
                        "with the same score.",
                    ),
                    Limitation(
                        "The record carries the files' own chromosome "
                        "spelling and biosample name, not the release's "
                        "rewritten ones, and no quality-control flag: a "
                        "flagged-but-kept release row is indistinguishable "
                        "here from an unflagged one.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One candidate-link row produces one enhancer-gene "
                    "record.",
                ),
            ),
        ),
    ),
)