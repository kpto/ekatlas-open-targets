"""The per-gene tractability bucket rows the pinned file states."""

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

from project.asset.target_tractability import TargetTractability


class TractabilityRows(SourceRelation[TargetTractability]):
    options = SourceRelationOptions(
        name="tractability_rows",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene the pinned tractability file states"
                ),
                identity=("ensembl_gene_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the per-gene tractability bucket assessments the "
                    "pinned file gives: for every gene the file states, the "
                    "membership it states for each of its 28 bucket columns, "
                    "as the file's own 0/1 flags under its own column "
                    "headers.",
                    limitations=(
                        Limitation(
                            "The bucket meanings live in the column headers "
                            "alone: the file states no definition of a "
                            "bucket, no expansion of the SM, AB, PR and OC "
                            "modality codes and none of the judgements the "
                            "buckets aggregate.",
                        ),
                        Limitation(
                            "The file's other 80 columns — the IDG family, "
                            "class and tier columns, GO terms, drug lists, "
                            "scores and predicted-tractability columns — "
                            "are not read here.",
                        ),
                        Limitation(
                            "The file states the gene by its Ensembl "
                            "identifier and a symbol column; the symbol is "
                            "not read here, and which genes reach a "
                            "consumer is the reading relation's decision, "
                            "not the file's.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene; no two rows share a gene "
                        "identifier."
                    ),
                    Claim(
                        "Every bucket cell the file states is 0 or 1; the "
                        "file states no empty bucket cell."
                    ),
                ),
            ),
        ),
    )

    ensembl_gene_id: Field[str] = field(
        name="ensembl_gene_id",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the file states for the row."
            ),
            null_meaning="The file states no gene identifier for this row.",
        ),
        meaning=Omitted,
    )
    sm_b1_approved_drug: Field[int] = field(
        name="SM_B1_Approved Drug",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'Approved Drug' (column SM_B1): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b2_advanced_clinical: Field[int] = field(
        name="SM_B2_Advanced Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'Advanced Clinical' (column SM_B2): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b3_phase_1_clinical: Field[int] = field(
        name="SM_B3_Phase 1 Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'Phase 1 Clinical' (column SM_B3): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b4_structure_with_ligand: Field[int] = field(
        name="SM_B4_Structure with Ligand",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'Structure with Ligand' (column SM_B4): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b5_high_quality_ligand: Field[int] = field(
        name="SM_B5_High-Quality Ligand",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'High-Quality Ligand' (column SM_B5): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b6_high_quality_pocket: Field[int] = field(
        name="SM_B6_High-Quality Pocket",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'High-Quality Pocket' (column SM_B6): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b7_med_quality_pocket: Field[int] = field(
        name="SM_B7_Med-Quality Pocket",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'Med-Quality Pocket' (column SM_B7): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    sm_b8_druggable_family: Field[int] = field(
        name="SM_B8_Druggable Family",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the SM "
                "bucket 'Druggable Family' (column SM_B8): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b1_approved_drug: Field[int] = field(
        name="AB_B1_Approved Drug",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'Approved Drug' (column AB_B1): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b2_advanced_clinical: Field[int] = field(
        name="AB_B2_Advanced Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'Advanced Clinical' (column AB_B2): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b3_phase_1_clinical: Field[int] = field(
        name="AB_B3_Phase 1 Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'Phase 1 Clinical' (column AB_B3): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b4_uniprot_loc_high_conf: Field[int] = field(
        name="AB_B4_UniProt loc high conf",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'UniProt loc high conf' (column AB_B4): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b5_go_cc_high_conf: Field[int] = field(
        name="AB_B5_GO CC high conf",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'GO CC high conf' (column AB_B5): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b6_uniprot_loc_med_conf: Field[int] = field(
        name="AB_B6_UniProt loc med conf",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'UniProt loc med conf' (column AB_B6): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b7_uniprot_sigp_or_tmhmm: Field[int] = field(
        name="AB_B7_UniProt SigP or TMHMM",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'UniProt SigP or TMHMM' (column AB_B7): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b8_go_cc_med_conf: Field[int] = field(
        name="AB_B8_GO CC med conf",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'GO CC med conf' (column AB_B8): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    ab_b9_human_protein_atlas_loc: Field[int] = field(
        name="AB_B9_Human Protein Atlas loc",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the AB "
                "bucket 'Human Protein Atlas loc' (column AB_B9): 1 where "
                "the file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b1_approved_drug: Field[int] = field(
        name="PR_B1_Approved Drug",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Approved Drug' (column PR_B1): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b2_advanced_clinical: Field[int] = field(
        name="PR_B2_Advanced Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Advanced Clinical' (column PR_B2): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b3_phase_1_clinical: Field[int] = field(
        name="PR_B3_Phase 1 Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Phase 1 Clinical' (column PR_B3): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b4_literature: Field[int] = field(
        name="PR_B4_Literature",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Literature' (column PR_B4): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b5_uniprot_ubiquitination: Field[int] = field(
        name="PR_B5_UniProt Ubiquitination",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'UniProt Ubiquitination' (column PR_B5): 1 where "
                "the file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b6_database_ubiquitination: Field[int] = field(
        name="PR_B6_Database Ubiquitination",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Database Ubiquitination' (column PR_B6): 1 where "
                "the file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b7_half_life_data: Field[int] = field(
        name="PR_B7_Half-life Data",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Half-life Data' (column PR_B7): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    pr_b8_small_molecule_binder: Field[int] = field(
        name="PR_B8_Small Molecule Binder",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the PR "
                "bucket 'Small Molecule Binder' (column PR_B8): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    oc_b1_approved_drug: Field[int] = field(
        name="OC_B1_Approved Drug",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the OC "
                "bucket 'Approved Drug' (column OC_B1): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    oc_b2_advanced_clinical: Field[int] = field(
        name="OC_B2_Advanced Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the OC "
                "bucket 'Advanced Clinical' (column OC_B2): 1 where the "
                "file states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
    oc_b3_phase_1_clinical: Field[int] = field(
        name="OC_B3_Phase 1 Clinical",
        definition=FieldDefinition(
            value=(
                "The file's statement of the gene's membership in the OC "
                "bucket 'Phase 1 Clinical' (column OC_B3): 1 where the file "
                "states membership, 0 where it does not."
            ),
            null_meaning="The file states no value for this cell.",
        ),
        meaning=Omitted,
    )
