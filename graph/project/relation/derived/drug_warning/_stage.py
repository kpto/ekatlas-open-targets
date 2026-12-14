"""The warning rows, molecule accessions and references the warning slice composes.

The warning rows are joined to their molecule's own accession and to the
accession of the molecule's parent — the hierarchy's parent linked back to
the molecule dictionary — and the joined rows state one row per warning with
its accessions. The per-warning rows are then joined to the reference rows
and the references collected per warning, and the release's deduplication
merges the warnings that carry identical information for the same drug.
"""

from project.modules.collect_drug_warnings import (
    collect_warning_ids,
    collect_warning_references,
    deduplicate_warnings,
)
from project.relation.source.chembl_drug_warning import ChemblDrugWarning
from project.relation.source.chembl_molecule_dictionary import (
    ChemblMoleculeDictionary,
)
from project.relation.source.chembl_molecule_hierarchy import (
    ChemblMoleculeHierarchy,
)
from project.relation.source.chembl_warning_refs import ChemblWarningRefs

warnings = ChemblDrugWarning.row_source()
molecules = ChemblMoleculeDictionary.row_source()
hierarchy = ChemblMoleculeHierarchy.row_source()
refs = ChemblWarningRefs.row_source()

parent_accessions = hierarchy.join(
    molecules,
    on=lambda parent_row, molecule_row: (
        parent_row.parent_molregno,
        molecule_row.molregno,
    ),
    how="inner",
)

with_molecules = warnings.join(
    molecules,
    on=lambda warning, molecule: (
        warning.molregno,
        molecule.molregno,
    ),
    how="left",
)

with_parents = with_molecules.join(
    parent_accessions,
    on=lambda stated, parents: (
        stated.left.extract(lambda warning: warning.molregno),
        parents.left.extract(lambda parent: parent.molregno),
    ),
    how="left",
)

warning_ids = with_parents.custom_op(collect_warning_ids)

warning_references = warning_ids.join(
    refs,
    on=lambda stated, ref: (
        stated.warning_id,
        ref.warning_id,
    ),
    how="left",
)

drug_warning_rows = (
    warning_references
    .custom_op(collect_warning_references)
    .custom_op(deduplicate_warnings)
)
