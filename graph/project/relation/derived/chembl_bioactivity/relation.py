"""The release's ChEMBL bioactivity dataset, re-stated from the pinned dump."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.chembl_bioactivity._stage import (
    bioactivity_rows,
)


class ChemblBioactivity(DerivedRelation(bioactivity_rows)):
    options = DerivedRelationOptions(
        name="chembl_bioactivity",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per bioactivity measurement and credited "
                    "target: the activities with a pChEMBL value on human "
                    "protein targets that map to an Ensembl gene of the "
                    "platform's universe, after the release's funnel"
                ),
                identity=("activity_id", "target_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's ChEMBL bioactivity: every "
                    "activity the pinned ChEMBL 37 dump states with a "
                    "pChEMBL value against a human protein target that "
                    "maps to a gene of the platform's universe, one row "
                    "per measurement and credited target, with the "
                    "measurement, assay, document, variant and "
                    "ligand-efficiency columns the release publishes.",
                    limitations=(
                        Limitation(
                            "The funnel is the release's declared policy, "
                            "re-stated as the assemble operation's stated "
                            "step: human taxon 9606, not a potential "
                            "duplicate, a protein target type, some "
                            "recorded value or comment, a target-"
                            "engagement assay type, a target mapped to a "
                            "gene, and a pChEMBL value; targeted-protein-"
                            "degradation measurements are excluded. The "
                            "release's guardrails fail the step on an "
                            "unknown measurement type or a non-nM unit; "
                            "this relation states an unmapped type as no "
                            "class rather than failing.",
                        ),
                        Limitation(
                            "The release resolves a target's components "
                            "to genes through its target dataset's "
                            "protein identifiers; this relation resolves "
                            "them through the accession resolution the "
                            "pinned Ensembl snapshot states. The two "
                            "paths are not reconciled, and the credited "
                            "gene sets can differ.",
                        ),
                        Limitation(
                            "The credit rule is the release's: a target "
                            "credits the genes of its binding-site "
                            "components where a site is recorded on one "
                            "of its mapped components, and every mapped "
                            "gene otherwise; the complex flag marks the "
                            "targets that credit more than one gene.",
                        ),
                        Limitation(
                            "The release maps a measurement's molecule to "
                            "its drug through the drug molecule dataset's "
                            "parent resolution; this relation maps the "
                            "molecule to the drug index where the "
                            "molecule itself is a drug, re-derives no "
                            "parent roll-up, and states no drug where "
                            "the molecule is not itself in the index.",
                        ),
                        Limitation(
                            "The release attaches the action types of the "
                            "curated mechanisms of action of the same "
                            "drug on the row's target; the mechanisms "
                            "this graph decodes are the trial-and-"
                            "literature candidates, not the curated "
                            "ChEMBL mechanisms, so this relation states "
                            "no action types.",
                        ),
                        Limitation(
                            "The measurement class and the depositor's "
                            "outcome are the release's mappings of the "
                            "standard type and the lowercased comment; "
                            "the pChEMBL value is ChEMBL's own "
                            "comparable-across-types convention, not a "
                            "computation of this graph.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one measurement and credited target; "
                        "no two rows share the activity and target pair.",
                    ),
                    Claim(
                        "Every stated target is a gene of the platform's "
                        "canonical-chromosome universe.",
                    ),
                ),
            ),
        ),
    )

    activity_id = computed_field(
        bioactivity_rows.shape.activity_id,
        definition=FieldDefinition(
            "ChEMBL's identifier of the measurement.",
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        bioactivity_rows.shape.target_id,
        definition=FieldDefinition(
            "The Ensembl gene the measurement is credited to: the gene of "
            "a binding-site component where ChEMBL records one, otherwise "
            "every gene of the target.",
        ),
        meaning=Omitted,
    )
    drug_from_source_id = computed_field(
        bioactivity_rows.shape.drug_from_source_id,
        definition=FieldDefinition(
            "The CHEMBL accession of the tested molecule.",
            null_meaning="The dump states no molecule for the activity.",
        ),
        meaning=Omitted,
    )
    drug_id = computed_field(
        bioactivity_rows.shape.drug_id,
        definition=FieldDefinition(
            "The CHEMBL accession of the platform's drug record for the "
            "tested molecule, where the molecule is itself a drug.",
            null_meaning="The tested molecule is not a drug of the index.",
        ),
        meaning=Omitted,
    )
    pchembl_value = computed_field(
        bioactivity_rows.shape.pchembl_value,
        definition=FieldDefinition(
            "ChEMBL's pChEMBL value: the negative base-10 logarithm of "
            "the molar half-maximal response, comparable across "
            "measurement types.",
        ),
        meaning=Omitted,
    )
    standard_measurement_type = computed_field(
        bioactivity_rows.shape.standard_measurement_type,
        definition=FieldDefinition(
            "The standardised measurement type ChEMBL states (e.g. "
            "'IC50').",
            null_meaning="The dump states no standardised type.",
        ),
        meaning=Omitted,
    )
    standard_measurement_value = computed_field(
        bioactivity_rows.shape.standard_measurement_value,
        definition=FieldDefinition(
            "The standardised measurement value.",
            null_meaning="The dump states no standardised value.",
        ),
        meaning=Omitted,
    )
    measurement_class = computed_field(
        bioactivity_rows.shape.measurement_class,
        definition=FieldDefinition(
            "What the measurement quantifies: affinity (Ki, Kd), "
            "inhibition (IC50) or functional potency (EC50, AC50, XC50, "
            "Potency, ED50) — the release's mapping of the standard "
            "type.",
        ),
        meaning=Omitted,
    )
    activity_outcome = computed_field(
        bioactivity_rows.shape.activity_outcome,
        definition=FieldDefinition(
            "The depositor's verdict where one is recorded: active, "
            "inactive or inconclusive, from the lowercased comment.",
            null_meaning="No depositor verdict is recorded.",
        ),
        meaning=Omitted,
    )
    assay_action_type = computed_field(
        bioactivity_rows.shape.assay_action_type,
        definition=FieldDefinition(
            "The action type ChEMBL records on the activity.",
            null_meaning="ChEMBL records no action type.",
        ),
        meaning=Omitted,
    )
    le = computed_field(
        bioactivity_rows.shape.le,
        definition=FieldDefinition(
            "ChEMBL's ligand efficiency for the activity.",
            null_meaning="The dump states no ligand efficiency.",
        ),
        meaning=Omitted,
    )
    lle = computed_field(
        bioactivity_rows.shape.lle,
        definition=FieldDefinition(
            "ChEMBL's lipophilic ligand efficiency for the activity.",
            null_meaning="The dump states no lipophilic ligand efficiency.",
        ),
        meaning=Omitted,
    )
    assay_id = computed_field(
        bioactivity_rows.shape.assay_id,
        definition=FieldDefinition(
            "ChEMBL's assay accession the measurement belongs to.",
        ),
        meaning=Omitted,
    )
    assay_type = computed_field(
        bioactivity_rows.shape.assay_type,
        definition=FieldDefinition(
            "The assay type ChEMBL assigns.",
            null_meaning="The dump states no assay type.",
        ),
        meaning=Omitted,
    )
    assay_description = computed_field(
        bioactivity_rows.shape.assay_description,
        definition=FieldDefinition(
            "The description of the assay ChEMBL states.",
            null_meaning="The dump states no assay description.",
        ),
        meaning=Omitted,
    )
    assay_organism = computed_field(
        bioactivity_rows.shape.assay_organism,
        definition=FieldDefinition(
            "The organism the assay was run in; homologue assays are kept "
            "and flagged by the confidence score.",
            null_meaning="The dump states no assay organism.",
        ),
        meaning=Omitted,
    )
    confidence_score = computed_field(
        bioactivity_rows.shape.confidence_score,
        definition=FieldDefinition(
            "ChEMBL's curation confidence score for the assay.",
            null_meaning="The dump states no confidence score.",
        ),
        meaning=Omitted,
    )
    variant_from_source = computed_field(
        bioactivity_rows.shape.variant_from_source,
        definition=FieldDefinition(
            "The mutation description the assay targets, where the dump "
            "names one; the placeholder mutation names no mutation.",
            null_meaning="The assay targets no named mutation.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        bioactivity_rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The CHEMBL accession of the ChEMBL target the assay "
            "measures against.",
            null_meaning="The dump states no target accession.",
        ),
        meaning=Omitted,
    )
    complex_flag = computed_field(
        bioactivity_rows.shape.complex_flag,
        definition=FieldDefinition(
            "Whether the measurement's ChEMBL target credits more than "
            "one gene.",
        ),
        meaning=Omitted,
    )
    document_id = computed_field(
        bioactivity_rows.shape.document_id,
        definition=FieldDefinition(
            "ChEMBL's document accession the measurement is cited from.",
            null_meaning="The dump cites the measurement to no document.",
        ),
        meaning=Omitted,
    )
    doc_type = computed_field(
        bioactivity_rows.shape.doc_type,
        definition=FieldDefinition(
            "The type of document ChEMBL assigns (e.g. 'PUBLICATION').",
            null_meaning="The dump states no document type.",
        ),
        meaning=Omitted,
    )
    pubmed_id = computed_field(
        bioactivity_rows.shape.pubmed_id,
        definition=FieldDefinition(
            "The PubMed identifier of the cited document.",
            null_meaning="The document carries no PubMed identifier.",
        ),
        meaning=Omitted,
    )
    year = computed_field(
        bioactivity_rows.shape.year,
        definition=FieldDefinition(
            "The year of the cited document.",
            null_meaning="The document carries no year.",
        ),
        meaning=Omitted,
    )
