"""The evidence-entry mechanics: the export's nested evidence entries
expanded to rows, flat under one meaning."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Definition,
    FLOAT,
    Nullable,
    NullableType,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.source.intact_interactors import IntactInteractors

intact_rows = IntactInteractors.row_source()

evidence = (
    intact_rows.shape.interaction
    .extract(lambda interaction: interaction.evidence)
    .alter_rows().expand()
)

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])

coalesce: Operation[
    [Selection[Nullable[str]], Selection[str]],
    str,
] = Operation(DEFAULT_OPERATIONS["coalesce"])

drop_null_identity: Operation[
    [Selection[str | None]],
    str,
] = Operation(DEFAULT_OPERATIONS["drop_null"])


class IntactEvidenceRows(Stage(intact_rows)):
    options = StageOptions(
        name="intact_evidence_rows",
        definition=Definition(
            grain=(
                "one row per evidence entry nested in one export "
                "statement that names both of its interactors"
            ),
            identity=("evidence_key",),
        ),
    )

    evidence_key = computed_field(
        concat(
            intact_rows.shape.source_info.extract(
                lambda source: source.source_database,
            ),
            value_expression("|"),
            intact_rows.shape.interactor_a.extract(lambda a: a.id),
            value_expression("|"),
            intact_rows.shape.interactor_b.extract(lambda b: b.id),
            value_expression("|"),
            evidence.extract(lambda entry: entry.interaction_identifier),
            value_expression("|"),
            evidence.extract(
                lambda entry: entry.interaction_detection_method_short_name,
            ),
            value_expression("|"),
            evidence.extract(lambda entry: entry.pubmed_id).apply(
                coalesce, value_expression(""),
            ),
        ),
        meaning=Omitted,
    )
    source = computed_field(
        intact_rows.shape.source_info.extract(
            lambda source: source.source_database,
        ).alter_rows().drop_null(),
        meaning=Omitted,
    )
    database_version = computed_field(
        intact_rows.shape.source_info.extract(
            lambda source: source.database_version,
        ),
        meaning=Omitted,
    )
    interactor_a = computed_field(
        intact_rows.shape.interactor_a.extract(lambda a: a.id),
        meaning=Omitted,
    )
    interactor_b = computed_field(
        intact_rows.shape.interactor_b.extract(lambda b: b.id)
        .apply(drop_null_identity),
        meaning=Omitted,
    )
    pair_score = computed_field(
        intact_rows.shape.interaction.extract(
            lambda interaction: interaction.interaction_score,
        ),
        meaning=Omitted,
    )
    evidence_score = computed_field(
        value_expression(None, logical_type=NullableType(FLOAT)),
        meaning=Omitted,
    )
    detection_method = computed_field(
        evidence.extract(
            lambda entry: entry.interaction_detection_method_short_name,
        ).alter_rows().drop_null(),
        meaning=Omitted,
    )
    detection_method_mi = computed_field(
        evidence.extract(
            lambda entry: entry.interaction_detection_method_mi_identifier,
        ),
        meaning=Omitted,
    )
    pubmed_id = computed_field(
        evidence.extract(lambda entry: entry.pubmed_id),
        meaning=Omitted,
    )
    interaction_identifier = computed_field(
        evidence.extract(lambda entry: entry.interaction_identifier),
        meaning=Omitted,
    )
    expansion_method_mi = computed_field(
        evidence.extract(lambda entry: entry.expansion_method_mi_identifier),
        meaning=Omitted,
    )
    expansion_method = computed_field(
        evidence.extract(lambda entry: entry.expansion_method_short_name),
        meaning=Omitted,
    )
    host_organism_tax_id = computed_field(
        evidence.extract(lambda entry: entry.host_organism_tax_id),
        meaning=Omitted,
    )
    host_organism = computed_field(
        evidence.extract(
            lambda entry: entry.host_organism_scientific_name,
        ),
        meaning=Omitted,
    )
    interaction_type_mi = computed_field(
        evidence.extract(
            lambda entry: entry.interaction_type_mi_identifier,
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        evidence.extract(lambda entry: entry.interaction_type_short_name),
        meaning=Omitted,
    )