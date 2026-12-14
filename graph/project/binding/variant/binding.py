"""Bind the variant index rows to the variant record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.variant.node import VariantNode
from project.relation.derived.alpha_missense_selected_predictions.relation import (
    AlphaMissenseSelectedPredictions,
)
from project.relation.derived.variant_index.relation import VariantIndex

annotated_rows = VariantIndex.row_source().join(
    AlphaMissenseSelectedPredictions.row_source(),
    on=lambda index, selected: (
        index.variant_id.alter_rows().drop_null(),
        selected.variant_id,
    ),
    how="left",
)

variant_binding = node_binding(
    target=VariantNode,
    rows=annotated_rows,
    bind=lambda row: NodeValues(
        build_key=row.left.extract(
            lambda index: index.variant_id,
        ).alter_rows().drop_null(),
        properties=VariantNode(
            alpha_missense_score=row.right.extract(
                lambda selected: selected.am_pathogenicity,
            ),
            alpha_missense_prediction=row.right.extract(
                lambda selected: selected.am_class,
            ),
            alpha_missense_transcript=row.right.extract(
                lambda selected: selected.transcript_id,
            ),
        ),
    ),
    name="variant_index_entries",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The variant_index relation, joined to "
                "alpha_missense_selected_predictions, fulfils the variant "
                "use as the platform's index entry: each index row "
                "supplies one variant record, keyed by the coordinate "
                "composition the sources state, covering every distinct "
                "genomic location and alleles the present variant sources "
                "jointly name; the 1,134,571 index rows the AlphaMissense "
                "files predict carry the selected pathogenicity score, "
                "classification and transcript, the remaining 7,385,076 "
                "rows carry no annotation, and a row naming no identifier "
                "supplies no record.",
                limitations=(
                    Limitation(
                        "The release applies an inclusion validation this "
                        "index does not re-run: the index asserts 1,538 "
                        "more records than the published release carries, "
                        "a net over-assertion whose per-record agreement "
                        "with the release is not yet verified."
                    ),
                    Limitation(
                        "The release resolves equal AlphaMissense scores "
                        "by VEP transcript consequence rank, which this "
                        "mirror does not state; the selected prediction "
                        "breaks equal scores by file precedence then "
                        "transcript identifier, so the annotated "
                        "transcript may differ from the release's."
                    ),
                    Limitation(
                        "The annotated transcript identifier carries the "
                        "files' version suffix; the transcript record's "
                        "identifier is versionless, so the two are not "
                        "directly comparable without stripping it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One variant index row produces one variant record."
                ),
            ),
        ),
    ),
)
