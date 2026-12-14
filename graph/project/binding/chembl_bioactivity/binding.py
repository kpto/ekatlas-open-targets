"""Bind the bioactivity rows to the measurement record."""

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

from project.graph.chembl_bioactivity.node import ChemblBioactivityNode
from project.relation.derived.chembl_bioactivity.relation import (
    ChemblBioactivity,
)

measurement_key: Operation[
    [
        Selection[str],
        Selection[str],
        Selection[str],
    ],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


chembl_bioactivity_binding = node_binding(
    target=ChemblBioactivityNode,
    rows=ChemblBioactivity.row_source(),
    bind=lambda row: NodeValues(
        build_key=measurement_key(
            row.activity_id.to_string(),
            value_expression("|"),
            row.target_id,
        ),
        properties=ChemblBioactivityNode(
            target_id=row.target_id,
            drug_from_source_id=row.drug_from_source_id,
            drug_id=row.drug_id,
            pchembl_value=row.pchembl_value,
            standard_measurement_type=row.standard_measurement_type,
            standard_measurement_value=row.standard_measurement_value,
            measurement_class=row.measurement_class,
            activity_outcome=row.activity_outcome,
            assay_action_type=row.assay_action_type,
            le=row.le,
            lle=row.lle,
            assay_id=row.assay_id,
            assay_type=row.assay_type,
            assay_description=row.assay_description,
            assay_organism=row.assay_organism,
            confidence_score=row.confidence_score,
            variant_from_source=row.variant_from_source,
            target_from_source_id=row.target_from_source_id,
            complex_flag=row.complex_flag,
            document_id=row.document_id,
            doc_type=row.doc_type,
            pubmed_id=row.pubmed_id,
            year=row.year,
        ),
    ),
    name="chembl_bioactivity_measurements",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The chembl_bioactivity relation fulfils the "
                "bioactivity-measurement use as the platform's record of "
                "ChEMBL's measurements: each row supplies one measurement "
                "record, keyed by the declared composition of the ChEMBL "
                "activity identifier and the credited gene — the release's "
                "own pair key — carrying the measurement, assay, document, "
                "variant and ligand-efficiency columns and the drug "
                "accession where the tested molecule is a drug; the "
                "release publishes 2,755,480 rows over its own target "
                "resolution, and this binding asserts the rows the pinned "
                "dump's funnel yields under the graph's accession "
                "resolution, a different claim from the release's "
                "publication, and the difference is stated, not "
                "reconciled.",
                limitations=(
                    Limitation(
                        "The release resolves a target's components to "
                        "genes through its target dataset's protein "
                        "identifiers; the graph resolves them through the "
                        "pinned Ensembl snapshot's gene-level UniProt "
                        "links, so the credited gene sets — and the row "
                        "count — can differ from the release's.",
                    ),
                    Limitation(
                        "The release maps molecules to drugs through the "
                        "drug molecule dataset's parent resolution; the "
                        "graph maps a molecule to the drug index only "
                        "where the molecule is itself a drug, so a "
                        "measurement on a salt of a drug carries no drug "
                        "identifier here.",
                    ),
                    Limitation(
                        "The release attaches the action types of the "
                        "curated mechanisms of action; the graph states "
                        "no action types, its mechanism slice decoding "
                        "only the trial-and-literature candidates.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One measurement row produces one measurement record, "
                    "and the declared composition names every stated "
                    "measurement-target pair without two rows colliding "
                    "on one key.",
                ),
            ),
        ),
    ),
)
