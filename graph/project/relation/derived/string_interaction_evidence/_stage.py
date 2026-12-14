"""The channel mechanics: the two pinned STRING files' channel scores
unpivoted to one row per positive channel, flat under one meaning."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.modules.unpivot_evidence_channels import unpivot_evidence_channels
from project.relation.source.string_links_detailed import StringLinksDetailed
from project.relation.source.string_links_full import StringLinksFull

detailed_rows = StringLinksDetailed.row_source()
full_rows = StringLinksFull.row_source()

detailed_channels = detailed_rows.custom_op(
    unpivot_evidence_channels,
    channels=[
        "neighborhood",
        "fusion",
        "cooccurence",
        "coexpression",
        "experimental",
        "database",
        "textmining",
    ],
    pair_score_column="combined_score",
)

full_channels = full_rows.custom_op(
    unpivot_evidence_channels,
    channels=["homology"],
    pair_score_column="combined_score",
)

channel_rows = detailed_channels.union(full_channels)


class StringChannelRows(Stage(channel_rows)):
    options = StageOptions(
        name="string_channel_rows",
        definition=Definition(
            grain=(
                "one row per positive evidence channel the pinned STRING "
                "files state for a protein pair order"
            ),
            identity=("protein1", "protein2", "channel"),
        ),
    )

    protein1 = computed_field(
        channel_rows.shape.protein1, name="protein1", meaning=Omitted,
    )
    protein2 = computed_field(
        channel_rows.shape.protein2, name="protein2", meaning=Omitted,
    )
    channel = computed_field(
        channel_rows.shape.channel, meaning=Omitted,
    )
    channel_score = computed_field(
        channel_rows.shape.channel_score, meaning=Omitted,
    )
    pair_score = computed_field(
        channel_rows.shape.pair_score, meaning=Omitted,
    )