"""The disease-target pairs the pinned effector-gene list states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.l2g_effector_gene_list import L2gEffectorGeneList


class L2gEffectorGeneListRows(SourceRelation[L2gEffectorGeneList]):
    options = SourceRelationOptions(
        name="l2g_effector_gene_list_rows",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per disease-target pair the pinned "
                    "effector-gene-list states"
                ),
                identity=("diseaseId", "targetId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the release's presumed-effector gene list: "
                    "every disease-target pair the pinned list states as "
                    "a presumed effector for the locus-to-gene model's "
                    "positive labels, exactly as the list states it.",
                    limitations=(
                        Limitation(
                            "The list states the release's label policy, "
                            "not a curation: its pairs are presumed "
                            "effectors assembled from rare-variant "
                            "evidence at the release's 0.91 score cut, "
                            "clinical precedence at APPROVAL or "
                            "PREAPPROVAL, and an OTG gold standard absent "
                            "from this mirror — the list cannot be "
                            "re-derived from the mirror's inputs and is "
                            "stated as the release built it.",
                        ),
                        Limitation(
                            "Presumed effectors are not curated causal "
                            "genes: the positive/negative boundary is the "
                            "list's policy, and the list carries no "
                            "score, grade or rationale on any pair.",
                        ),
                        Limitation(
                            "The list states no locus, credible set or "
                            "variant: each row names a disease in one of "
                            "eight ontologies — MONDO, HP, EFO, Orphanet, "
                            "MP, OBA, GO or OTAR — and a gene by its "
                            "Ensembl identifier.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one disease-target pair; no two rows "
                        "state one pair."
                    ),
                    Claim(
                        "Every stated gene identifier is an Ensembl gene "
                        "identifier; no cell of the list is empty."
                    ),
                    Claim(
                        "Every stated disease identifier carries one of "
                        "the eight ontology prefixes the list states — "
                        "MONDO, HP, EFO, Orphanet, MP, OBA, GO or OTAR — "
                        "and the list resolves none of them to a single "
                        "ontology."
                    ),
                ),
            ),
        ),
    )

    disease_id: Field[str] = field(
        name="diseaseId",
        definition=FieldDefinition(
            value=(
                "The disease identifier the list states for the pair, in "
                "whichever of the list's eight ontologies the release's "
                "label step used."
            ),
            null_meaning="The list states no disease identifier for this row.",
        ),
        meaning=Omitted,
    )
    target_id: Field[str] = field(
        name="targetId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the list states for the "
                "pair's gene."
            ),
            null_meaning="The list states no gene identifier for this row.",
        ),
        meaning=Omitted,
    )