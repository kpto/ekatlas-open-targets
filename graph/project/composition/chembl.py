"""The ChEMBL family's composition fragment.

Owned by this family's author: the ChEMBL family adds the PostgreSQL dump
adapter that decodes the pinned ChEMBL 37 archive's tables — one step per
declared table, restoring into a scratch cluster the step owns and exports
to Parquet — so the family's warnings, measurements and target classes rest
on the ChEMBL release itself. The adapter's toolchain location is a project
prerequisite the fragment names at composition.
"""

from collections.abc import Mapping
from pathlib import Path

from project.modules.assemble_bioactivity import (
    AssembleBioactivityEmitter,
    CreditTargetGenesEmitter,
    FlattenActivitiesEmitter,
    FlattenAnnotatedActivitiesEmitter,
    FlattenComponentGenesEmitter,
    FlattenCreditedActivitiesEmitter,
    FlattenSitePairsEmitter,
)
from project.modules.collect_drug_warnings import (
    CollectWarningIdsEmitter,
    CollectWarningReferencesEmitter,
    DeduplicateWarningsEmitter,
)
from project.modules.collect_term_genes import (
    CollectChemblClassGenesEmitter,
)
from project.modules.resolve_accessions import (
    CollectUniprotGenePairsEmitter,
    FlattenGeneLinksEmitter,
    GeneIdentityPairsEmitter,
)
from project.modules.chembl_dump import (
    ChemblDumpExecutor,
    ChemblDumpPlanner,
)

#: The project directory (graph/) this fragment's package lives under.
_PROJECT = Path(__file__).parents[2]

OPERATIONS = ()

OPERATOR_EMITTERS = ()

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "collect_warning_ids": CollectWarningIdsEmitter(),
    "collect_warning_references": CollectWarningReferencesEmitter(),
    "deduplicate_warnings": DeduplicateWarningsEmitter(),
    "collect_uniprot_gene_pairs": CollectUniprotGenePairsEmitter(),
    "flatten_gene_links": FlattenGeneLinksEmitter(),
    "gene_identity_pairs": GeneIdentityPairsEmitter(),
    "collect_chembl_class_genes": CollectChemblClassGenesEmitter(),
    "flatten_component_genes": FlattenComponentGenesEmitter(),
    "flatten_site_pairs": FlattenSitePairsEmitter(),
    "credit_target_genes": CreditTargetGenesEmitter(),
    "flatten_activities": FlattenActivitiesEmitter(),
    "flatten_credited_activities": FlattenCreditedActivitiesEmitter(),
    "flatten_annotated_activities": FlattenAnnotatedActivitiesEmitter(),
    "assemble_bioactivity": AssembleBioactivityEmitter(),
}

PLANNERS = (
    ChemblDumpPlanner(
        pg_bin=_PROJECT / ".scratch" / "chembl-restore" / "pgenv" / "bin",
        scratch=_PROJECT / ".scratch" / "chembl-decode",
    ),
)

EXECUTORS = (ChemblDumpExecutor(),)
