"""The component, activity and annotation rows the bioactivity slice composes.

The credit side states the release's component rule: the dump's component
rows join their accessions to the platform's accession resolution, the
binding-site pairs state where a site is recorded, and the credit operation
states which genes each target credits. The activity side states the
release's funnel rows: every activity joined to its assay and target, then
to the credited gene, the molecule and drug accessions, the document and the
variant, and the ligand-efficiency values; the assemble operation applies
the funnel and the value mappings.
"""

from project.modules.assemble_bioactivity import (
    assemble_bioactivity,
    credit_target_genes,
    flatten_activities,
    flatten_annotated_activities,
    flatten_component_genes,
    flatten_credited_activities,
    flatten_site_pairs,
)
from project.relation.derived.drug_index.relation import DrugIndex
from project.relation.derived.uniprot_gene_resolution.relation import (
    UniprotGeneResolution,
)
from project.relation.source.chembl_activities import ChemblActivities
from project.relation.source.chembl_assays import ChemblAssays
from project.relation.source.chembl_binding_sites import ChemblBindingSites
from project.relation.source.chembl_component_sequences import (
    ChemblComponentSequences,
)
from project.relation.source.chembl_docs import ChemblDocs
from project.relation.source.chembl_ligand_eff import ChemblLigandEff
from project.relation.source.chembl_molecule_dictionary import (
    ChemblMoleculeDictionary,
)
from project.relation.source.chembl_site_components import (
    ChemblSiteComponents,
)
from project.relation.source.chembl_target_components import (
    ChemblTargetComponents,
)
from project.relation.source.chembl_target_dictionary import (
    ChemblTargetDictionary,
)
from project.relation.source.chembl_variant_sequences import (
    ChemblVariantSequences,
)

component_rows = (
    ChemblTargetComponents.row_source()
    .join(
        ChemblComponentSequences.row_source(),
        on=lambda link, seq: (link.component_id, seq.component_id),
        how="inner",
    )
    .join(
        UniprotGeneResolution.row_source(),
        on=lambda joined, resolution: (
            joined.right.extract(lambda seq: seq.accession),
            resolution.accession,
        ),
        how="left",
    )
)

component_genes = component_rows.custom_op(flatten_component_genes)

site_pairs = (
    ChemblBindingSites.row_source()
    .join(
        ChemblSiteComponents.row_source(),
        on=lambda site, comp: (site.site_id, comp.site_id),
        how="inner",
    )
    .custom_op(flatten_site_pairs)
)

mapped_components = component_genes.join(
    site_pairs,
    on=lambda genes, pair: (genes.component_id, pair.component_id),
    how="left",
)

credited_targets = mapped_components.custom_op(credit_target_genes)

activity_rows = (
    ChemblActivities.row_source()
    .join(
        ChemblAssays.row_source(),
        on=lambda activity, assay: (activity.assay_id, assay.assay_id),
        how="inner",
    )
    .join(
        ChemblTargetDictionary.row_source(),
        on=lambda joined, target: (
            joined.right.extract(lambda assay: assay.tid),
            target.tid,
        ),
        how="left",
    )
)

activity_context = activity_rows.custom_op(flatten_activities)

funnel_rows = (
    activity_context.join(
        credited_targets,
        on=lambda context, credited: (context.tid, credited.tid),
        how="inner",
    )
    .join(
        ChemblMoleculeDictionary.row_source(),
        on=lambda joined, molecule: (
            joined.left.extract(lambda context: context.molregno),
            molecule.molregno,
        ),
        how="left",
    )
    .join(
        DrugIndex.row_source(),
        on=lambda joined, drug: (
            joined.right.extract(lambda molecule: molecule.chembl_id),
            drug.molecule_id,
        ),
        how="left",
    )
)

credited_activities = funnel_rows.custom_op(flatten_credited_activities)

annotated_rows = (
    credited_activities.join(
        ChemblDocs.row_source(),
        on=lambda context, doc: (context.doc_id, doc.doc_id),
        how="left",
    )
    .join(
        ChemblVariantSequences.row_source(),
        on=lambda joined, variant: (
            joined.left.extract(lambda context: context.variant_id),
            variant.variant_id,
        ),
        how="left",
    )
)

annotated_activities = annotated_rows.custom_op(flatten_annotated_activities)

bioactivity_rows = annotated_activities.join(
    ChemblLigandEff.row_source(),
    on=lambda context, eff: (context.activity_id, eff.activity_id),
    how="left",
).custom_op(assemble_bioactivity)
