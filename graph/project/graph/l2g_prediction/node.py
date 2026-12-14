"""The platform's locus-to-gene record: one (credible set, gene) pair."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class L2GPredictionNode(Node):

    options = NodeOptions(
        name="l2g_prediction",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one (credible set, gene) pair as the platform's "
                "locus-to-gene assessment: the record a researcher reaches "
                "when asking which genes the release's locus-to-gene model "
                "considered for a fine-mapped GWAS locus, and what the "
                "release's feature step stated about the pair.",
                limitations=(
                    Limitation(
                        "A record's existence asserts only that the "
                        "release's feature step stated the pair as a "
                        "candidate with its features; it asserts no model "
                        "verdict — the score, the per-feature SHAP values "
                        "and the 0.05 survival cut that decide the "
                        "published dataset's rows are model outputs this "
                        "slice does not re-run, and the trained model is "
                        "a binary artifact whose training chain is not "
                        "re-derivable here: its gold-standard input is "
                        "absent from this mirror. The release states its "
                        "training data as facts this slice records rather "
                        "than recomputes: 190,340 labeled pairs, split "
                        "154,523 train and 22,490 test, with 13,327 lost "
                        "and 73 predefined test genes.",
                    ),
                    Limitation(
                        "The release's 0.05 cut is a policy on an "
                        "uncalibrated model probability: a pair absent "
                        "from the published dataset is not a pair the "
                        "model scored low — it may sit below the cut or "
                        "outside the protein-coding universe the "
                        "published dataset keeps.",
                    ),
                    Limitation(
                        "The model's positive labels are presumed "
                        "effectors — the release's effector-gene-list "
                        "policy, an evidence-based boundary at a 0.91 "
                        "rare-variant score cut — not curated causal "
                        "genes.",
                    ),
                    Limitation(
                        "The record's credible set and gene are the "
                        "matrix's own identifiers; no credible-set or "
                        "target record is linked from it here.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One record is one (credible set, gene) candidate pair "
                    "the release's feature step stated; no two records "
                    "share one pair.",
                ),
                Claim(
                    "Every record names exactly one credible-set "
                    "identifier and one Ensembl gene identifier.",
                ),
            ),
        ),
    )