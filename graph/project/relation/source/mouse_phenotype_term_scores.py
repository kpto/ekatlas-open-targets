"""The mouse-phenotype term scores the pinned file states."""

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

from project.asset.target_prioritisation_inputs import (
    TargetPrioritisationInputs,
)


class MousePhenotypeTermScores(SourceRelation[TargetPrioritisationInputs]):
    options = SourceRelationOptions(
        name="mouse_phenotype_term_scores",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per mouse-phenotype term the pinned file "
                    "states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the mouse-phenotype term scores the pinned file "
                    "gives: for every phenotype term the file carries, the "
                    "label and the score the file states for it.",
                    limitations=(
                        Limitation(
                            "The file states no target key: every score is "
                            "term-level content, and no per-target "
                            "attribution is derivable from the file.",
                        ),
                        Limitation(
                            "The file carries a fourth, unnamed column: "
                            "empty on 27 of its 28 rows and '*' on the row "
                            "for MP:0005386. The column states nothing the "
                            "relation reads, and no relation reads it.",
                        ),
                        Limitation(
                            "The file states no policy for its scores — no "
                            "direction, scale or threshold; what a score "
                            "means beyond the file's own numbers is outside "
                            "this relation.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one phenotype term; no two rows share a "
                        "term identifier."
                    ),
                ),
            ),
        ),
    )

    phenotype_term_id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value=(
                "The mouse-phenotype (MP) term identifier the file states "
                "for the score."
            ),
            null_meaning="The file states no term identifier for this row.",
        ),
        meaning=Omitted,
    )
    label: Field[str] = field(
        name="label",
        definition=FieldDefinition(
            value=(
                "The label the file states for the phenotype term, in the "
                "file's own words."
            ),
            null_meaning="The file states no label for this term.",
        ),
        meaning=Omitted,
    )
    score: Field[float] = field(
        name="score",
        definition=FieldDefinition(
            value=(
                "The score the file states for the phenotype term, in the "
                "file's own numbers."
            ),
            null_meaning="The file states no score for this term.",
        ),
        meaning=Omitted,
    )
