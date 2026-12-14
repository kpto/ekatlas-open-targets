"""The pinned ChEMBL 37 PostgreSQL dump archive of the release mirror."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)


class ChemblPostgresqlDump(Asset):

    options = AssetOptions(
        name="chembl_postgresql_dump",
        version="37",
        profile=AssetProfile(
            subject=(
                "the ChEMBL 37 PostgreSQL database as the release "
                "pipeline's pinned pg_dump archive states it"
            ),
            coverage=(
                "every table of the ChEMBL 37 database the archive holds; "
                "this slice's relations declare the tables and columns the "
                "slice reads"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the ChEMBL 37 PostgreSQL dump the release pipeline's input "
                "stage fetched for this release"
            ),
        ),
        layout=AssetLayout(
            kind="postgresql-pg-dump-archive",
            locator=str(
                Path(__file__).parents[3]
                / "source" / "input" / "chembl" / "chembl.tar.gz"
            ),
            format="chembl-pg-dump",
            members={
                "chembl_activities": "activities",
                "chembl_assays": "assays",
                "chembl_ligand_eff": "ligand_eff",
                "chembl_target_dictionary": "target_dictionary",
                "chembl_target_components": "target_components",
                "chembl_component_sequences": "component_sequences",
                "chembl_binding_sites": "binding_sites",
                "chembl_site_components": "site_components",
                "chembl_molecule_dictionary": "molecule_dictionary",
                "chembl_docs": "docs",
                "chembl_variant_sequences": "variant_sequences",
                "chembl_drug_warning": "drug_warning",
                "chembl_warning_refs": "warning_refs",
                "chembl_molecule_hierarchy": "molecule_hierarchy",
                "chembl_component_class": "component_class",
            },
            properties={
                "dump_member": (
                    "chembl_37/chembl_37_postgresql/chembl_37_postgresql.dmp"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Back the ChEMBL slice's source relations: the ChEMBL 37 "
                "tables the pinned archive states, decoded as the archive "
                "states them, so the slice's warnings, measurements and "
                "target classes rest on the ChEMBL release itself rather "
                "than on a pipeline intermediate.",
                limitations=(
                    Limitation(
                        "A PostgreSQL custom-format pg_dump archive nested "
                        "in a tar: it is not relational until a PostgreSQL "
                        "client tool restores it, and the decode is this "
                        "slice's adapter step, not the archive's own claim."
                    ),
                    Limitation(
                        "The archive holds the whole ChEMBL 37 database; "
                        "the tables and columns the slice declares are the "
                        "slice's reading scope, and every other table the "
                        "archive states backs no relation here."
                    ),
                    Limitation(
                        "A snapshot of ChEMBL 37 as the release pipeline "
                        "fetched it; it does not state current ChEMBL "
                        "content, and the pinned intermediate of the "
                        "molecule slice remains the drug slice's source."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The archive's dump member is the ChEMBL 37 PostgreSQL "
                    "dump the release pipeline fetched from the ChEMBL 37 "
                    "release directory."
                ),
                Claim(
                    "Restoring a table states its rows, grain and absence "
                    "as ChEMBL 37 states them."
                ),
            ),
        ),
    )
