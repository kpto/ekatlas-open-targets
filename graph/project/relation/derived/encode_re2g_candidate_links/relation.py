"""The rE2G candidate links the release's own score bounds keep."""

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
    value_expression,
)

from project.expression.within_closed_bounds import within_closed_bounds
from project.relation.source.encode_re2g_rows import EncodeRe2gRows

# The release's own score policy for the rE2G candidate links: a closed
# interval, 0.6 the inclusive minimum and 1.0 the inclusive maximum.
candidate_link_rows = EncodeRe2gRows.row_source().where(
    lambda link: within_closed_bounds(
        link.score,
        value_expression(0.6),
        value_expression(1.0),
    ).alter_rows().drop_null()
)


class EncodeRe2gCandidateLinks(DerivedRelation(candidate_link_rows)):
    options = DerivedRelationOptions(
        name="encode_re2g_candidate_links",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per candidate enhancer-gene link the pinned "
                    "rE2G files state whose stated score lies within the "
                    "release's closed bounds"
                ),
                identity=(
                    "file_accession",
                    "chromosome",
                    "start",
                    "end",
                    "target_gene_ensembl_id",
                    "target_gene_symbol",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the ENCODE rE2G release's candidate "
                    "enhancer-gene links within the release's own score "
                    "bounds: every candidate link the pinned files state "
                    "whose model score lies in the closed interval from "
                    "0.6 to 1.0 — a declared selection of the release's "
                    "score policy, not a re-measurement of the links.",
                    limitations=(
                        Limitation(
                            "The bounds are the release's score policy: a "
                            "setting, stated here as a closed interval "
                            "whose low end is the inclusive minimum and "
                            "whose high end the inclusive maximum. The "
                            "release states no justification for 0.6, "
                            "and the score's meaning — an ABC-style model "
                            "output — lives in the source release's own "
                            "description, which the files do not restate. "
                            "A null score neither passes nor fails the "
                            "bounds and supplies no row; the pinned files "
                            "state no null score, measured."
                        ),
                        Limitation(
                            "The release additionally excludes links "
                            "whose gene it cannot resolve in its target "
                            "universe, whose biosample name it cannot "
                            "resolve in its mapping, or whose interval "
                            "type it does not know; this relation "
                            "restates none of those policies. Measured "
                            "against the published reference: every "
                            "published row matches a pinned-file row on "
                            "the composed key, the published score range "
                            "lies within the bounds, all three stated "
                            "interval classes are the release's known "
                            "types, and 368 of the 369 stated biosample "
                            "names appear in the release's mapping."
                        ),
                        Limitation(
                            "The files state no row identifier, so the "
                            "identity is this declared composition. It is "
                            "stated once per in-bounds row, measured; the "
                            "release's own identifier — a hash over "
                            "chromosome, start, end, gene, study and "
                            "type without the gene symbol — repeats "
                            "2,246 times in the published dataset, "
                            "because the files state one Ensembl "
                            "identifier under a second symbol in some "
                            "rows."
                        ),
                        Limitation(
                            "The chromosome spelling is the files' own "
                            "(chr1 to chr22, chrX); the release rewrites "
                            "it to bare numbers. The biosample is a name "
                            "as stated, not a resolved Cell Line or "
                            "Uberon identifier. The release's nine QC "
                            "flags, its recomputed distance to TSS and "
                            "its paired resource score are not restated; "
                            "the files' own feature columns ride in the "
                            "source relation."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one candidate link the pinned files "
                        "state with a score inside the closed bounds; no "
                        "two rows share one composed key.",
                    ),
                    Claim(
                        "Every row's score lies between 0.6 and 1.0, "
                        "both ends inclusive.",
                    ),
                ),
            ),
        ),
    )

    file_accession = computed_field(
        candidate_link_rows.shape.file_accession,
        definition=FieldDefinition(
            "The ENCODE file accession the link's pinned file carries as "
            "its own name.",
        ),
        meaning=Omitted,
    )
    chromosome = computed_field(
        candidate_link_rows.shape.chromosome,
        definition=FieldDefinition(
            "The interval's chromosome in the files' own spelling.",
        ),
        meaning=Omitted,
    )
    start = computed_field(
        candidate_link_rows.shape.start,
        definition=FieldDefinition(
            "The interval's start coordinate as the files state it.",
        ),
        meaning=Omitted,
    )
    end = computed_field(
        candidate_link_rows.shape.end,
        definition=FieldDefinition(
            "The interval's end coordinate as the files state it.",
        ),
        meaning=Omitted,
    )
    target_gene_ensembl_id = computed_field(
        candidate_link_rows.shape.target_gene_ensembl_id,
        definition=FieldDefinition(
            "The gene's Ensembl identifier as the files state it.",
        ),
        meaning=Omitted,
    )
    target_gene_symbol = computed_field(
        candidate_link_rows.shape.target_gene_symbol,
        definition=FieldDefinition(
            "The gene symbol the files state for the link's gene — a "
            "label that joins the identifier in the composed key because "
            "one Ensembl identifier stands under a second symbol in some "
            "rows.",
        ),
        meaning=Omitted,
    )
    score = computed_field(
        candidate_link_rows.shape.score,
        definition=FieldDefinition(
            "The candidate link's model score as the files state it.",
        ),
        meaning=Omitted,
    )