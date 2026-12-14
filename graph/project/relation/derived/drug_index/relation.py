"""The drug index's universe: molecules a declared drug criterion names."""

from typing import cast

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
    RowSource,
    computed_field,
)

from project.relation.derived.drugbank_xref_molecules.relation import (
    DrugbankXrefMolecules,
)
from project.relation.derived.mapped_molecule_accessions.relation import (
    MappedMoleculeAccessions,
)
from project.relation.source.chembl_molecule import ChemblMolecule

criterion_rows = (
    DrugbankXrefMolecules.row_source()
    .union(
        cast(
            RowSource[DrugbankXrefMolecules],
            MappedMoleculeAccessions.row_source(),
        ),
    )
    .distinct()
)

stated_rows = criterion_rows.join(
    ChemblMolecule.row_source(),
    on=lambda accessions, molecule: (
        accessions.molecule_id,
        molecule.id.alter_rows().drop_null(),
    ),
)


class DrugIndex(DerivedRelation(stated_rows)):
    options = DerivedRelationOptions(
        name="drug_index",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct molecule accession that a "
                    "declared drug criterion names and that the pinned "
                    "intermediate states"
                ),
                identity=("molecule_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the drug index's universe: every ChEMBL molecule "
                    "the pinned intermediate states for which at least one "
                    "declared drug criterion holds — a DrugBank "
                    "cross-reference the intermediate folds in, or an "
                    "accession the clinical-report mapping or the "
                    "literature mechanism-of-action extraction names.",
                    limitations=(
                        Limitation(
                            "The consortium's code declares the drug policy "
                            "as a four-way OR — DrugBank cross-reference, "
                            "clinical report, mechanism of action, chemical "
                            "probe — and this index implements three of the "
                            "four: the AACT mechanism asset states trial "
                            "drug names, not accessions, and the chemical "
                            "probe criterion needs the probe workbook's "
                            "multi-sheet probe list, so neither is "
                            "re-derived here. The published dataset's prose "
                            "lists a different set of criteria; prose "
                            "policy and code policy diverge, and neither is "
                            "machine-checkable."
                        ),
                        Limitation(
                            "No clinical stage is stated: the intermediate "
                            "carries no stage field, and re-deriving stage "
                            "from the trial assets would attach molecules "
                            "to trials by name. The release's "
                            "withdrawal-to-approval folding and its "
                            "parent/child stage roll-up are therefore "
                            "absent, not reproduced."
                        ),
                        Limitation(
                            "The clinical-report criterion is read through "
                            "the pipeline's own mapping; a drug the "
                            "pipeline's name resolution missed is absent "
                            "here whatever the trial assets state."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule the pinned intermediate "
                        "states for which at least one declared criterion "
                        "holds; the accession names it."
                    ),
                ),
            ),
        ),
    )

    molecule_id = computed_field(
        stated_rows.shape.on,
        definition=FieldDefinition(
            "The molecule's CHEMBL accession as the intermediate states it.",
        ),
        meaning=Omitted,
    )