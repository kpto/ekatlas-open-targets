"""The mechanism candidates the pinned intermediate states.

The intermediate states no row identity of its own, so this relation states
no contract; the candidate relation that declares the composition it keys on
carries the contract.
"""

from ekatlas import (
    Array,
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.drug_mechanism_candidates import DrugMechanismCandidates


class MechanismCandidateStatements(SourceRelation[DrugMechanismCandidates]):
    options = SourceRelationOptions(
        name="mechanism_candidate_statements",
        contract=Omitted,
    )

    parent_chembl_id: Field[str] = field(
        name="parentChemblId",
        definition=FieldDefinition(
            value=(
                "The parent CHEMBL accession the pipeline resolved for the "
                "candidate's drug."
            ),
            null_meaning="The pipeline resolved no parent accession.",
        ),
        meaning=Omitted,
    )
    chembl_ids: Field[Array[str]] = field(
        name="chemblIds",
        definition=FieldDefinition(
            value=(
                "The CHEMBL accessions the pipeline resolved for the "
                "candidate's drug, parent first where the pipeline states "
                "one."
            ),
            null_meaning="The pipeline resolved no accession.",
        ),
        meaning=Omitted,
    )
    maximum_clinical_stage: Field[str] = field(
        name="maximumClinicalStage",
        definition=FieldDefinition(
            value=(
                "The maximum clinical stage the pipeline states for the "
                "candidate's drug."
            ),
            null_meaning="The pipeline states no clinical stage.",
        ),
        meaning=Omitted,
    )
    drug_type: Field[str] = field(
        name="drugType",
        definition=FieldDefinition(
            value=(
                "The drug-type label the pipeline states for the "
                "candidate's drug."
            ),
            null_meaning="The pipeline states no drug type.",
        ),
        meaning=Omitted,
    )
    target_from_source: Field[str] = field(
        name="targetFromSource",
        definition=FieldDefinition(
            value=(
                "The target text the extraction stated for the candidate."
            ),
            null_meaning="The extraction stated no target text.",
        ),
        meaning=Omitted,
    )
    targets: Field[Array[str]] = field(
        name="targets",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifiers the pipeline resolved for the "
                "candidate's target."
            ),
            null_meaning="The pipeline resolved no target gene.",
        ),
        meaning=Omitted,
    )
    target_symbols: Field[Array[str]] = field(
        name="targetSymbols",
        definition=FieldDefinition(
            value=(
                "The gene symbols the pipeline resolved for the "
                "candidate's target."
            ),
            null_meaning="The pipeline resolved no target symbol.",
        ),
        meaning=Omitted,
    )
    target_type: Field[str] = field(
        name="targetType",
        definition=FieldDefinition(
            value=(
                "The target-type label the extraction states for the "
                "candidate."
            ),
            null_meaning="The extraction states no target type.",
        ),
        meaning=Omitted,
    )
    action_type: Field[str] = field(
        name="actionType",
        definition=FieldDefinition(
            value=(
                "The action-type label the extraction states for the "
                "candidate."
            ),
            null_meaning="The extraction states no action type.",
        ),
        meaning=Omitted,
    )
    mechanism_of_action: Field[str] = field(
        name="mechanismOfAction",
        definition=FieldDefinition(
            value=(
                "The mechanism text the extraction states for the "
                "candidate."
            ),
            null_meaning="The extraction states no mechanism text.",
        ),
        meaning=Omitted,
    )
    confidence: Field[float] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The confidence the extraction assigns the candidate."
            ),
            null_meaning="The extraction assigns no confidence.",
        ),
        meaning=Omitted,
    )
    statement_type: Field[str] = field(
        name="statementType",
        definition=FieldDefinition(
            value=(
                "The statement-type label the extraction gives the "
                "candidate."
            ),
            null_meaning="The extraction gives no statement type.",
        ),
        meaning=Omitted,
    )
    source_regime: Field[str] = field(
        name="source",
        definition=FieldDefinition(
            value=(
                "The extraction regime the candidate comes from: the trial "
                "text or the literature."
            ),
            null_meaning="The intermediate states no regime for the row.",
        ),
        meaning=Omitted,
    )
    doc_ids: Field[Array[str]] = field(
        name="docIds",
        definition=FieldDefinition(
            value=(
                "The document identifiers the extraction states for the "
                "candidate."
            ),
            null_meaning="The extraction states no document.",
        ),
        meaning=Omitted,
    )
    quote: Field[str] = field(
        name="quote",
        definition=FieldDefinition(
            value=(
                "The source text the extraction quotes as the candidate's "
                "evidence."
            ),
            null_meaning="The extraction quotes no source text.",
        ),
        meaning=Omitted,
    )
    quote_doc_id: Field[str] = field(
        name="quoteDocId",
        definition=FieldDefinition(
            value=(
                "The document identifier the extraction gives the quoted "
                "text."
            ),
            null_meaning="The extraction gives no document for the quote.",
        ),
        meaning=Omitted,
    )
