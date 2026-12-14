"""Bind the chemical-probe index to the chemical-probe record."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Operation,
    Purpose,
    Selection,
    node_binding,
    value_expression,
)

from project.graph.chemical_probe.node import ChemicalProbeNode
from project.relation.derived.chemical_probe_index.relation import (
    ChemicalProbeIndex,
)

pair_key: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


chemical_probe_binding = node_binding(
    target=ChemicalProbeNode,
    rows=ChemicalProbeIndex.row_source(),
    bind=lambda row: NodeValues(
        build_key=pair_key(
            row.probe_id.alter_rows().drop_null(),
            value_expression("|"),
            row.target_id,
        ),
        properties=ChemicalProbeNode(
            target_from_source=row.target_from_source,
            compound_name=row.compound_name,
            drug_id=row.drug_id,
            mechanism_of_action=row.mechanism_of_action,
            control_name=row.control_name,
            is_high_quality=row.is_high_quality,
            is_experimental=row.is_experimental,
            is_calculated=row.is_calculated,
            probe_likeness_score=row.probe_likeness_score,
            cells_score=row.cells_score,
            organisms_score=row.organisms_score,
        ),
    ),
    name="chemical_probe_index",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The chemical_probe_index relation fulfils the "
                "chemical-probe use as the platform's record of "
                "probe-target pairs: each pair supplies one record, keyed "
                "by the declared composition of the probe identifier and "
                "the resolved Ensembl gene accession the workbook and the "
                "resolution state, and carrying the probe's stated "
                "characteristics; the release publishes 1,265 rows over "
                "1,248 probes with its UniProt resolution and its "
                "compound-set URLs, so this binding asserts the mirror's "
                "1,244 pairs over 1,244 probes under the catalogue "
                "resolution and without URLs, a different claim from the "
                "release's publication, and the difference is stated, not "
                "reconciled.",
                limitations=(
                    Limitation(
                        "The release's dataset splits the action text "
                        "into members, carries the compound-set URLs and "
                        "fans 17 probes over more than one row; the "
                        "records here state the action text as the "
                        "workbook states it, no URLs, and one row per "
                        "resolved pair.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One index row produces one chemical-probe record, "
                    "and the declared composition names all 1,244 pairs "
                    "the pinned workbook's human annotations resolve "
                    "without two rows colliding on one key.",
                ),
            ),
        ),
    ),
)
