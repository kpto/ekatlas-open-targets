"""The release pipeline's candidate-mechanism regime, as the pinned intermediate states it."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions import Operation
from ekatlas.distribution.languages.expressions.model.public import Selection

from project.relation.source.mechanism_candidate_statements import (
    MechanismCandidateStatements,
)

rows = MechanismCandidateStatements.row_source()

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


class MechanismCandidates(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="mechanism_candidates",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per trial-or-literature mechanism candidate "
                    "the pinned intermediate states for a drug"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the release pipeline's candidate-mechanism "
                    "regime: every trial-or-literature mechanism candidate "
                    "the pinned intermediate states for a drug or clinical "
                    "candidate — the mechanism text, action type, the "
                    "accessions and target genes the pipeline resolved, "
                    "the clinical stage and drug type it states, the "
                    "confidence the extractor assigned, and the source "
                    "text it quotes.",
                    limitations=(
                        Limitation(
                            "The curated ChEMBL mechanism regime is "
                            "absent: the release's published dataset also "
                            "carries mechanisms curated in ChEMBL itself, "
                            "read from the release's Postgres dump archive, "
                            "which this graph does not decode. The "
                            "published dataset mixes the regimes in one "
                            "grain; this relation states one regime."
                        ),
                        Limitation(
                            "The release gates candidate publication by "
                            "confidence and stage policy — a minimum "
                            "confidence per regime, a stage-exemption list, "
                            "a link share, and a class-level gene collapse "
                            "above twenty targets — and its reconciliation "
                            "intermediate keeps 4,266 of these 10,890 "
                            "candidates; the gate's constants are the "
                            "release's policy, visible only in the pinned "
                            "intermediate's kept view, and are not "
                            "re-derived here."
                        ),
                        Limitation(
                            "The confidence is the extractor's "
                            "self-assessment; nothing here verifies it."
                        ),
                        Limitation(
                            "The accessions and target genes are the "
                            "pipeline's resolution of trial drug names and "
                            "target text — the trial-text input names drugs "
                            "by trial text only — and nothing here re-runs "
                            "that resolution."
                        ),
                        Limitation(
                            "The intermediate states no row identifier: "
                            "the evidence key is the declared composition "
                            "of the regime, the quote's document, the "
                            "parent accession, the mechanism text, the "
                            "statement type and the quote — a change to "
                            "any part names a different candidate."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one candidate mechanism statement; no "
                        "two rows share the evidence-key composition."
                    ),
                    Claim(
                        "Every row names its drug by at least one CHEMBL "
                        "accession the pipeline resolved, and at least one "
                        "target gene."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        concat(
            rows.shape.source_regime,
            value_expression("|"),
            rows.shape.quote_doc_id,
            value_expression("|"),
            rows.shape.parent_chembl_id,
            value_expression("|"),
            rows.shape.mechanism_of_action,
            value_expression("|"),
            rows.shape.statement_type,
            value_expression("|"),
            rows.shape.quote,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the regime, the quote's document, "
            "the parent accession, the mechanism text, the statement type "
            "and the quote joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    parent_chembl_id = computed_field(
        rows.shape.parent_chembl_id,
        definition=FieldDefinition(
            "The parent CHEMBL accession the pipeline resolved for the "
            "candidate's drug.",
        ),
        meaning=Omitted,
    )
    chembl_ids = computed_field(
        rows.shape.chembl_ids,
        definition=FieldDefinition(
            "The CHEMBL accessions the pipeline resolved for the "
            "candidate's drug.",
        ),
        meaning=Omitted,
    )
    maximum_clinical_stage = computed_field(
        rows.shape.maximum_clinical_stage,
        definition=FieldDefinition(
            "The maximum clinical stage the pipeline states for the "
            "candidate's drug.",
        ),
        meaning=Omitted,
    )
    drug_type = computed_field(
        rows.shape.drug_type,
        definition=FieldDefinition(
            "The drug-type label the pipeline states for the candidate's "
            "drug.",
        ),
        meaning=Omitted,
    )
    target_from_source = computed_field(
        rows.shape.target_from_source,
        definition=FieldDefinition(
            "The target text the extraction stated for the candidate.",
        ),
        meaning=Omitted,
    )
    targets = computed_field(
        rows.shape.targets,
        definition=FieldDefinition(
            "The Ensembl gene identifiers the pipeline resolved for the "
            "candidate's target.",
        ),
        meaning=Omitted,
    )
    target_symbols = computed_field(
        rows.shape.target_symbols,
        definition=FieldDefinition(
            "The gene symbols the pipeline resolved for the candidate's "
            "target.",
        ),
        meaning=Omitted,
    )
    target_type = computed_field(
        rows.shape.target_type,
        definition=FieldDefinition(
            "The target-type label the extraction states for the "
            "candidate.",
        ),
        meaning=Omitted,
    )
    action_type = computed_field(
        rows.shape.action_type,
        definition=FieldDefinition(
            "The action-type label the extraction states for the "
            "candidate.",
        ),
        meaning=Omitted,
    )
    mechanism_of_action = computed_field(
        rows.shape.mechanism_of_action,
        definition=FieldDefinition(
            "The mechanism text the extraction states for the candidate.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        rows.shape.confidence,
        definition=FieldDefinition(
            "The confidence the extraction assigns the candidate.",
        ),
        meaning=Omitted,
    )
    statement_type = computed_field(
        rows.shape.statement_type,
        definition=FieldDefinition(
            "The statement-type label the extraction gives the candidate.",
        ),
        meaning=Omitted,
    )
    source_regime = computed_field(
        rows.shape.source_regime,
        definition=FieldDefinition(
            "The extraction regime the candidate comes from: the trial "
            "text or the literature.",
        ),
        meaning=Omitted,
    )
    doc_ids = computed_field(
        rows.shape.doc_ids,
        definition=FieldDefinition(
            "The document identifiers the extraction states for the "
            "candidate.",
        ),
        meaning=Omitted,
    )
    quote = computed_field(
        rows.shape.quote,
        definition=FieldDefinition(
            "The source text the extraction quotes as the candidate's "
            "evidence.",
        ),
        meaning=Omitted,
    )
    quote_doc_id = computed_field(
        rows.shape.quote_doc_id,
        definition=FieldDefinition(
            "The document identifier the extraction gives the quoted text.",
        ),
        meaning=Omitted,
    )
