"""The project's one graph declaration."""

from ekatlas import Claim, Graph, GraphOptions, Limitation, Meaning, Purpose


class ProjectGraph(Graph):

    options = GraphOptions(
        name="project",
        meaning=Meaning(
            purpose=Purpose(
                "Support systematic identification and prioritisation of "
                "therapeutic drug targets: for a researcher exploring the "
                "platform, answer which molecular targets are implicated in "
                "which diseases, what evidence and annotation underpin each "
                "implication, and how the integrated evidence ranks the pair "
                "among candidate targets.",
                limitations=(
                    Limitation(
                        "An association is a hypothesis-level prioritisation "
                        "signal, not a causal, mechanistic or clinical claim; "
                        "its score ranks target-disease pairs within a release "
                        "and is not a confidence measure or a probability."
                    ),
                    Limitation(
                        "Absence of an association is not evidence of absence; "
                        "coverage is bounded by the evidence sources and "
                        "mappings pinned in this release."
                    ),
                    Limitation(
                        "Prioritisation attributes are hypothesis-generation "
                        "context, not approval, prescribing or clinical "
                        "guidance."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Targets are identified by Ensembl gene identifiers; "
                    "diseases by Experimental Factor Ontology terms."
                ),
                Claim(
                    "Every association names exactly one target and one "
                    "disease, and links back to the evidence rows it was "
                    "built from."
                ),
            ),
        ),
    )