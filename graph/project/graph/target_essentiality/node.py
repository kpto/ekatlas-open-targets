"""The platform's target-essentiality record: a gene's DepMap assessment."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class TargetEssentialityNode(Node):

    options = NodeOptions(
        name="target_essentiality",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a gene's CRISPR-screen essentiality assessment from "
                "the pinned DepMap data: the record a researcher reaches "
                "when asking whether a target is commonly essential across "
                "cancer models.",
                limitations=(
                    Limitation(
                        "The assessment is the pinned DepMap files' own: "
                        "the record carries the file's most-negative gene "
                        "effect and its common-essentials membership, not a "
                        "recomputed score. The release's 'below -1 is a "
                        "dependency' rule is the release's policy and is "
                        "not applied here.",
                    ),
                    Limitation(
                        "A record exists only where the matrix's gene label "
                        "resolves within the platform's gene universe; the "
                        "labels that resolve to nothing carry no record.",
                    ),
                    Limitation(
                        "The record carries no model, tissue or lineage "
                        "context: the release's per-tissue screen nesting "
                        "needs the DepMap model and omics files this slice "
                        "does not read.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A target-essentiality record is one platform gene with "
                    "its DepMap assessment, identified by the Ensembl gene "
                    "identifier the platform's resolution gives.",
                ),
            ),
        ),
    )

    is_essential: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the gene's matrix label appears on the pinned "
                    "DepMap common-essentials list.",
                ),
            ),
        ),
    )
    models_stated: PropertySlot[int] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The number of DepMap models the pinned matrix states a "
                    "non-empty gene effect for.",
                ),
            ),
        ),
    )
    most_negative_effect: PropertySlot[float] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The most negative gene-effect value the pinned matrix "
                    "states for the gene across its models.",
                ),
            ),
        ),
    )
