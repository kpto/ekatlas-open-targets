"""Bind the five pinned safety sources to the safety-event record."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    BindingOptions,
    Claim,
    Meaning,
    NodeValues,
    Nullable,
    Purpose,
    node_binding,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.graph.target_safety_event.node import TargetSafetyEventNode
from project.relation.derived.gene_symbol_resolution.relation import (
    GeneSymbolResolution,
)
from project.relation.source.safety_adverse_effect_rows import (
    SafetyAdverseEffectRows,
)
from project.relation.source.safety_aopwiki_records import SafetyAopwikiRecords
from project.relation.source.safety_risk_rows import SafetyRiskRows
from project.relation.source.safety_secondary_pharmacology_records import (
    SafetySecondaryPharmacologyRecords,
)
from project.relation.source.safety_toxcast_rows import SafetyToxcastRows

concat: Operation[
    [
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

concat_gene: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])

toxcast_rows = SafetyToxcastRows.row_source().join(
    GeneSymbolResolution.row_source(),
    on=lambda assay, resolution: (
        assay.official_symbol.alter_rows().drop_null(),
        resolution.symbol,
    ),
    how="inner",
)


adverse_effect_safety_binding = node_binding(
    target=TargetSafetyEventNode,
    rows=SafetyAdverseEffectRows.row_source().distinct(),
    bind=lambda row: NodeValues(
        build_key=concat(
            value_expression("adverse_effects"),
            value_expression("|"),
            row.ensembl_id,
            value_expression("|"),
            row.symptom,
            value_expression("|"),
            row.effect,
        ).alter_rows().drop_null(),
        properties=TargetSafetyEventNode(),
    ),
    name="adverse_effect_safety_events",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The safety_adverse_effect_rows relation fulfils the "
                "safety-event use as the platform's adverse-effect entry: "
                "the distinct gene-symptom-effect compositions the pinned "
                "file states supply one record each, the event identity "
                "this fulfilment declares as the file stem, gene, symptom "
                "and effect joined by vertical bars. The file's 4,939 rows "
                "state 1,909 such compositions; rows repeating a composition "
                "state the same event, and the file's evidence columns — "
                "biological system, ontology identifier, publication, "
                "reference, target symbol, uberon code and URL — are not "
                "carried by the record. The file's Ensembl identifiers all "
                "sit within the platform's gene universe.",
            ),
            claims=(
                Claim(
                    "One adverse-effect record is produced per distinct "
                    "gene-symptom-effect composition the file states.",
                ),
            ),
        ),
    ),
)


safety_risk_binding = node_binding(
    target=TargetSafetyEventNode,
    rows=SafetyRiskRows.row_source(),
    bind=lambda row: NodeValues(
        build_key=concat(
            value_expression("safety_risks"),
            value_expression("|"),
            row.ensembl_id,
            value_expression("|"),
            row.event,
            value_expression("|"),
            row.event_id,
        ).alter_rows().drop_null(),
        properties=TargetSafetyEventNode(),
    ),
    name="safety_risk_events",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The safety_risk_rows relation fulfils the safety-event use "
                "as the platform's curated-risk entry: each curated risk "
                "the pinned file states supplies one record keyed by the "
                "risk's gene, event and event-identifier composition with "
                "the file stem prefixed. The file states 77 risks, each on "
                "its own row; every Ensembl identifier sits within the "
                "platform's gene universe.",
            ),
            claims=(
                Claim(
                    "One risk record is produced per stated risk row.",
                ),
            ),
        ),
    ),
)


toxcast_safety_binding = node_binding(
    target=TargetSafetyEventNode,
    rows=toxcast_rows,
    bind=lambda row: NodeValues(
        build_key=concat_gene(
            value_expression("toxcast"),
            value_expression("|"),
            row.right.extract(
                lambda resolution: resolution.ensembl_gene_id,
            ),
            value_expression("|"),
            row.left.extract(
                lambda assay: assay.assay_component_endpoint_name,
            ),
        ).alter_rows().drop_null(),
        properties=TargetSafetyEventNode(),
    ),
    name="toxcast_safety_events",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The safety_toxcast_rows relation, read against the "
                "gene_symbol_resolution relation, fulfils the safety-event "
                "use as the platform's assay-observation entry: each assay "
                "endpoint the file states for a gene symbol the platform "
                "resolves supplies one record keyed by the resolved gene, "
                "the endpoint and the file stem. The file's 759 rows "
                "supply 732 records: 24 rows state no symbol and 3 rows "
                "state symbols the platform's resolution does not resolve. "
                "The file's event-identifier column is empty on every row "
                "and carries no identity.",
            ),
            claims=(
                Claim(
                    "One assay-observation record is produced per resolved "
                    "gene-symbol and endpoint composition.",
                ),
            ),
        ),
    ),
)


secondary_pharmacology_binding = node_binding(
    target=TargetSafetyEventNode,
    rows=SafetySecondaryPharmacologyRecords.row_source(),
    bind=lambda row: NodeValues(
        build_key=concat(
            value_expression("secondary_pharmacology"),
            value_expression("|"),
            row.gene_id,
            value_expression("|"),
            row.event,
            value_expression("|"),
            row.event_id,
        ).alter_rows().drop_null(),
        properties=TargetSafetyEventNode(),
    ),
    name="secondary_pharmacology_safety_events",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The safety_secondary_pharmacology_records relation "
                "fulfils the safety-event use as the platform's "
                "secondary-pharmacology entry: each observation record the "
                "pinned document states supplies one record keyed by the "
                "record's gene, event and event-identifier composition "
                "with the document stem prefixed. The document states 210 "
                "records, each on its own row; every gene identifier sits "
                "within the platform's gene universe.",
            ),
            claims=(
                Claim(
                    "One secondary-pharmacology record is produced per "
                    "stated record row.",
                ),
            ),
        ),
    ),
)


aopwiki_safety_binding = node_binding(
    target=TargetSafetyEventNode,
    rows=SafetyAopwikiRecords.row_source(),
    bind=lambda row: NodeValues(
        build_key=concat(
            value_expression("aopwiki"),
            value_expression("|"),
            row.gene_id,
            value_expression("|"),
            row.event,
            value_expression("|"),
            row.url,
        ).alter_rows().drop_null(),
        properties=TargetSafetyEventNode(),
    ),
    name="aopwiki_safety_events",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The safety_aopwiki_records relation fulfils the "
                "safety-event use as the platform's AOP-Wiki entry: each "
                "gene-to-AOP link the pinned document states supplies one "
                "record keyed by the link's gene, event and AOP-page "
                "composition with the document stem prefixed. The document "
                "states 227 links, each on its own row; every gene "
                "identifier sits within the platform's gene universe. The "
                "document's event-identifier field is empty on most "
                "records and carries no identity.",
            ),
            claims=(
                Claim(
                    "One AOP-Wiki record is produced per stated link row.",
                ),
            ),
        ),
    ),
)
