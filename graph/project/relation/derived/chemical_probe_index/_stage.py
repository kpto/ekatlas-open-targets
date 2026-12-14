"""The resolved probe-target rows, the probe entries and the validated
compound links the chemical_probe_index composes.

The workbook's target annotations are scoped to the organism the sheet
states for them and their gene names resolved through the platform's
gene-symbol resolution; the resolved rows are joined to the probe entries
the workbook states, and the links file's ChEMBL accessions to the pinned
molecule intermediate that validates them. Each stage flattens one join
level under the column names the index composes; the stages are pure
mechanics toward one domain concept and carry no independent caveat.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.chembl_molecule import ChemblMolecule
from project.relation.source.probe_compound_links import ProbeCompoundLinks
from project.relation.source.probe_entries import ProbeEntries
from project.relation.source.probe_targets import ProbeTargets
from project.relation.derived.gene_symbol_resolution.relation import (
    GeneSymbolResolution,
)

human_target_rows = ProbeTargets.row_source().where(
    lambda row: row.organism.alter_rows().drop_null()
    .equals("Homo sapiens")
)

resolved_rows = human_target_rows.join(
    GeneSymbolResolution.row_source(),
    on=lambda row, resolution: (
        row.gene_name.alter_rows().drop_null(),
        resolution.symbol,
    ),
    how="inner",
)


class ResolvedProbeTargets(Stage(resolved_rows)):
    options = StageOptions(
        name="resolved_probe_targets",
        definition=Definition(
            grain=(
                "one row per probe-target annotation the pinned sheet "
                "states for a human organism whose gene name the platform's "
                "gene-symbol resolution resolves, under the column names "
                "the index composes"
            ),
            identity=("probe_id", "target_id"),
        ),
    )

    probe_id = computed_field(
        resolved_rows.shape.left.extract(lambda row: row.probe_id),
        meaning=Omitted,
    )
    target_from_source = computed_field(
        resolved_rows.shape.left.extract(
            lambda row: row.target_from_source,
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        resolved_rows.shape.right.extract(
            lambda resolution: resolution.ensembl_gene_id,
        ),
        meaning=Omitted,
    )
    mechanism_of_action = computed_field(
        resolved_rows.shape.left.extract(lambda row: row.action),
        meaning=Omitted,
    )
    probe_likeness_score = computed_field(
        resolved_rows.shape.left.extract(
            lambda row: row.probe_likeness_score,
        ),
        meaning=Omitted,
    )
    cells_score = computed_field(
        resolved_rows.shape.left.extract(
            lambda row: row.cells_score,
        ),
        meaning=Omitted,
    )
    organisms_score = computed_field(
        resolved_rows.shape.left.extract(
            lambda row: row.organisms_score,
        ),
        meaning=Omitted,
    )


entry_rows = ResolvedProbeTargets.row_source().join(
    ProbeEntries.row_source(),
    on=lambda target, entry: (
        target.probe_id.alter_rows().drop_null(),
        entry.probe_id.alter_rows().drop_null(),
    ),
    how="inner",
)


class ProbeEntryRows(Stage(entry_rows)):
    options = StageOptions(
        name="probe_entry_rows",
        definition=Definition(
            grain=(
                "one row per resolved probe-target annotation with the "
                "probe entry the workbook states for its probe, under the "
                "column names the index composes"
            ),
            identity=("probe_id", "target_id"),
        ),
    )

    probe_id = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.probe_id,
        ),
        meaning=Omitted,
    )
    target_from_source = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.target_from_source,
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.target_id,
        ),
        meaning=Omitted,
    )
    mechanism_of_action = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.mechanism_of_action,
        ),
        meaning=Omitted,
    )
    probe_likeness_score = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.probe_likeness_score,
        ),
        meaning=Omitted,
    )
    cells_score = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.cells_score,
        ),
        meaning=Omitted,
    )
    organisms_score = computed_field(
        entry_rows.shape.left.extract(
            lambda target: target.organisms_score,
        ),
        meaning=Omitted,
    )
    compound_name = computed_field(
        entry_rows.shape.right.extract(
            lambda entry: entry.compound_name,
        ),
        meaning=Omitted,
    )
    control_name = computed_field(
        entry_rows.shape.right.extract(
            lambda entry: entry.control_name,
        ),
        meaning=Omitted,
    )
    high_quality = computed_field(
        entry_rows.shape.right.extract(
            lambda entry: entry.high_quality,
        ),
        meaning=Omitted,
    )
    experimental = computed_field(
        entry_rows.shape.right.extract(
            lambda entry: entry.experimental,
        ),
        meaning=Omitted,
    )
    calculated = computed_field(
        entry_rows.shape.right.extract(
            lambda entry: entry.calculated,
        ),
        meaning=Omitted,
    )


linked_molecules = ProbeCompoundLinks.row_source().join(
    ChemblMolecule.row_source(),
    on=lambda link, molecule: (
        link.chembl_id.alter_rows().drop_null(),
        molecule.id.alter_rows().drop_null(),
    ),
    how="inner",
)


class ValidatedProbeLinks(Stage(linked_molecules)):
    options = StageOptions(
        name="validated_probe_links",
        definition=Definition(
            grain=(
                "one row per compound the pinned links file states whose "
                "ChEMBL accession the pinned molecule intermediate carries"
            ),
            identity=("probe_id",),
        ),
    )

    probe_id = computed_field(
        linked_molecules.shape.left.extract(
            lambda link: link.probe_id,
        ),
        meaning=Omitted,
    )
    drug_id = computed_field(
        linked_molecules.shape.right.extract(
            lambda molecule: molecule.id,
        ),
        meaning=Omitted,
    )


index_rows = ProbeEntryRows.row_source().join(
    ValidatedProbeLinks.row_source(),
    on=lambda entry, linked: (
        entry.probe_id.alter_rows().drop_null(),
        linked.probe_id.alter_rows().drop_null(),
    ),
    how="left",
)
