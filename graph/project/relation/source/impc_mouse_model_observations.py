"""The mouse-model phenotype annotations the pinned IMPC file states."""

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

from project.asset.impc_mouse_models import ImpcMouseModels


class ImpcMouseModelObservations(SourceRelation[ImpcMouseModels]):
    options = SourceRelationOptions(
        name="impc_mouse_model_observations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per mouse-model annotation the pinned IMPC "
                    "file states"
                ),
                identity=("model_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the IMPC mouse-model phenotype annotations "
                    "exactly as the pinned file declares them: the model "
                    "accession and the phenotype list the file gives it.",
                    limitations=(
                        Limitation(
                            "The model accession composes an MGI gene "
                            "accession with the model's allelic composition "
                            "and stage; the gene alone is not the file's "
                            "key and this relation does not separate it.",
                        ),
                        Limitation(
                            "The phenotype list stays one field: its terms "
                            "are not rows here, and no term is resolved to "
                            "the MP namespace or to a human target.",
                        ),
                        Limitation(
                            "The file states no literature reference, no "
                            "genetic-background column and no phenotype "
                            "class; the release's other IMPC files carry "
                            "them and no relation here reads them.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The file states one row per model annotation; no "
                        "two rows share a model accession, and every stated "
                        "row carries a model accession and a non-empty "
                        "phenotype list."
                    ),
                ),
            ),
        ),
    )

    model_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The model accession the file states: an MGI gene "
                "accession followed by '#' and the model's allelic "
                "composition and stage."
            ),
            null_meaning=(
                "The file states no model accession for this row."
            ),
        ),
        meaning=Omitted,
    )
    model_phenotypes: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The phenotype observations the file states for the model "
                "as one comma-separated list of 'MP CURIE label' terms."
            ),
            null_meaning=(
                "The file states no phenotype list for this row."
            ),
        ),
        meaning=Omitted,
    )