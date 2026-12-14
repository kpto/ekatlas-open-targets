"""The platform's safety-event record: a gene's stated safety event."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class TargetSafetyEventNode(Node):

    options = NodeOptions(
        name="target_safety_event",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a safety-event statement about a target from the "
                "pinned safety-evidence files: the record a researcher "
                "reaches when asking what adverse effects, risks, assay "
                "observations or pathway links the sources state for a "
                "target.",
                limitations=(
                    Limitation(
                        "The event text is the source file's own; the "
                        "release's harmonisation of event wording across "
                        "sources is not re-derived here, and the same event "
                        "stated by two sources stays two records.",
                    ),
                    Limitation(
                        "The five pinned files carry different evidence "
                        "kinds — curated adverse effects, curated risks, "
                        "assay observations, secondary pharmacology and "
                        "AOP-Wiki pathway links — with different evidential "
                        "weight; one record kind carries them all and "
                        "asserts no ranking among them.",
                    ),
                    Limitation(
                        "The published reference safety table carries rows "
                        "this slice's files do not state, including "
                        "pharmacogenomics rows; no record here asserts "
                        "them.",
                    ),
                    Limitation(
                        "Most AOP-Wiki records are flagged not "
                        "human-applicable by the file itself; the flag is "
                        "not a declared field, and an AOP-Wiki record must "
                        "not be read as a human safety statement.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A safety-event record is one gene's one stated safety "
                    "event, identified by the source, gene and event "
                    "composition each fulfilment declares.",
                ),
            ),
        ),
    )
