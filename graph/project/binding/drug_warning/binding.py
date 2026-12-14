"""Bind the curated warnings to the drug-warning record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.drug_warning.node import DrugWarningNode
from project.relation.derived.drug_warning.relation import DrugWarning


drug_warning_binding = node_binding(
    target=DrugWarningNode,
    rows=DrugWarning.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id,
        properties=DrugWarningNode(
            chembl_ids=row.chembl_ids,
            toxicity_class=row.toxicity_class,
            country=row.country,
            description=row.description,
            reference_ids=row.reference_ids,
            reference_sources=row.reference_sources,
            reference_urls=row.reference_urls,
            warning_type=row.warning_type,
            year=row.year,
            efo_term=row.efo_term,
            efo_id=row.efo_id,
            efo_id_for_warning_class=row.efo_id_for_warning_class,
        ),
    ),
    name="chembl_drug_warnings",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_warning relation fulfils the drug-warning use as "
                "the platform's record of ChEMBL's curated warnings: each "
                "row supplies one warning record, keyed by the lowest "
                "ChEMBL warning identifier of the merged warning, carrying "
                "the accessions of the molecules the warning names and the "
                "class, country, description, year, EFO mapping and "
                "references ChEMBL states; the release publishes 2,009 "
                "warnings and the pinned dump's 2,304 warnings merge under "
                "the release's deduplication to the same 2,009, so this "
                "binding asserts the release's publication exactly, and "
                "the warning's molecules reach no drug record here except "
                "as the accessions the record carries.",
                limitations=(
                    Limitation(
                        "The release keys a warning by its own warning "
                        "identifier and merges warnings that resolve to "
                        "the same drug; the key here is that merged "
                        "identifier, and the merge is the declared step "
                        "of the relation the binding reads.",
                    ),
                    Limitation(
                        "The release serves the warnings per molecule "
                        "through a view that explodes the accessions; "
                        "this binding carries the accessions on the "
                        "record and explodes none.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One warning row produces one warning record, and the "
                    "merged identifier names all 2,009 warnings the pinned "
                    "dump states without two rows colliding on one key.",
                ),
            ),
        ),
    ),
)
