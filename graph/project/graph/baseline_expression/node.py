"""The platform's baseline-expression record: one aggregated expression measurement."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class BaselineExpressionNode(Node):

    options = NodeOptions(
        name="baseline_expression",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one aggregated expression measurement as the "
                "platform's baseline-expression record: the entry a "
                "researcher reaches when asking what the pinned study "
                "aggregations state about a target's expression in a "
                "tissue or cell type.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that a pinned "
                        "intermediate states the measurement; it asserts "
                        "nothing about how the measurement was computed, "
                        "and carries no quality flag, no curated parent "
                        "biosample and no resolved proteomics target "
                        "identity."
                    ),
                    Limitation(
                        "The record is keyed by the declared composition "
                        "of target, datasource, datatype, unit, tissue, "
                        "cell type and the two source labels, not by a "
                        "platform accession."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A baseline-expression record is one aggregated "
                    "expression measurement: a target's expression "
                    "distribution in one tissue or cell type, stated by "
                    "one study aggregation for one datasource, datatype "
                    "and unit.",
                ),
            ),
        ),
    )