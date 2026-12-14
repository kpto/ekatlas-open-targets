"""The Gene2Phenotype panels' curated gene-disease evidence slice."""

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

from project.relation.source.gene2phenotype_cancer_panel import (
    Gene2PhenotypeCancerPanel,
)
from project.relation.source.gene2phenotype_cardiac_panel import (
    Gene2PhenotypeCardiacPanel,
)
from project.relation.source.gene2phenotype_dd_panel import (
    Gene2PhenotypeDdPanel,
)
from project.relation.source.gene2phenotype_ear_panel import (
    Gene2PhenotypeEarPanel,
)
from project.relation.source.gene2phenotype_eye_panel import (
    Gene2PhenotypeEyePanel,
)
from project.relation.source.gene2phenotype_skeletal_panel import (
    Gene2PhenotypeSkeletalPanel,
)
from project.relation.source.gene2phenotype_skin_panel import (
    Gene2PhenotypeSkinPanel,
)

rows = (
    Gene2PhenotypeCancerPanel.row_source()
    .union(
        cast(
            RowSource[Gene2PhenotypeCancerPanel],
            Gene2PhenotypeCardiacPanel.row_source(),
        ),
    )
    .union(
        cast(
            RowSource[Gene2PhenotypeCancerPanel],
            Gene2PhenotypeDdPanel.row_source(),
        ),
    )
    .union(
        cast(
            RowSource[Gene2PhenotypeCancerPanel],
            Gene2PhenotypeEarPanel.row_source(),
        ),
    )
    .union(
        cast(
            RowSource[Gene2PhenotypeCancerPanel],
            Gene2PhenotypeEyePanel.row_source(),
        ),
    )
    .union(
        cast(
            RowSource[Gene2PhenotypeCancerPanel],
            Gene2PhenotypeSkeletalPanel.row_source(),
        ),
    )
    .union(
        cast(
            RowSource[Gene2PhenotypeCancerPanel],
            Gene2PhenotypeSkinPanel.row_source(),
        ),
    )
    .distinct()
)


class Gene2PhenotypeEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="gene2phenotype_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per Gene2Phenotype curation entry the seven "
                    "panel files state, each entry once"
                ),
                identity=("g2p_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the Gene2Phenotype panels' curated gene-disease "
                    "evidence: every entry the pinned panel files state — "
                    "the gene, the disease it is curated against, the "
                    "confidence, the consequences, the mechanism, the panel "
                    "membership and the cited publications — each entry "
                    "once.",
                    limitations=(
                        Limitation(
                            "Panel membership is the files' own "
                            "semicolon-joined string stated as one value; "
                            "splitting it into panels is a separate "
                            "declaration."
                        ),
                        Limitation(
                            "The confidence column states one vocabulary "
                            "that mixes strength categories with a method "
                            "descriptor; ordering the categories, or "
                            "mapping them onto a score, is a policy this "
                            "relation does not declare, and the relation "
                            "states no score."
                        ),
                        Limitation(
                            "The variant consequence and molecular "
                            "mechanism columns are the files' own text: an "
                            "entry can state several consequence terms, and "
                            "ranking them onto one sequence-ontology term "
                            "collapses curated mechanisms; nothing here "
                            "supplies a direction of effect."
                        ),
                        Limitation(
                            "The disease name is the curation's own label, "
                            "with any gene-specific qualifier the curator "
                            "wrote; rewriting or stripping the label is not "
                            "performed here."
                        ),
                        Limitation(
                            "The gene and disease identities are the files' "
                            "symbols, MIM numbers and MONDO strings: "
                            "resolving them onto platform identities is a "
                            "separate mapping not performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curation entry, named by the "
                        "Gene2Phenotype accession the files state; no two "
                        "rows share one accession."
                    ),
                    Claim(
                        "An entry curated for several panels is repeated "
                        "identically in each of those files; each such "
                        "entry is stated once, and the panel column names "
                        "every panel it belongs to."
                    ),
                ),
            ),
        ),
    )

    g2p_id = computed_field(
        rows.shape.g2p_id,
        name="g2p_id",
        definition=FieldDefinition(
            "The Gene2Phenotype accession the files state for the entry.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.gene_symbol,
        definition=FieldDefinition(
            "The gene symbol the curation states for the entry.",
        ),
        meaning=Omitted,
    )
    gene_mim = computed_field(
        rows.shape.gene_mim,
        definition=FieldDefinition(
            "The gene's MIM number as the curation states it.",
        ),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.disease_name,
        definition=FieldDefinition(
            "The disease name the curation states for the entry, with any "
            "gene-specific qualifier the curator wrote.",
        ),
        meaning=Omitted,
    )
    disease_mim = computed_field(
        rows.shape.disease_mim,
        definition=FieldDefinition(
            "The disease's MIM number when the curation states one.",
        ),
        meaning=Omitted,
    )
    disease_mondo = computed_field(
        rows.shape.disease_mondo,
        definition=FieldDefinition(
            "The disease's MONDO identifier when the curation states one.",
        ),
        meaning=Omitted,
    )
    allelic_requirement = computed_field(
        rows.shape.allelic_requirement,
        definition=FieldDefinition(
            "The allelic requirement the curation states for the "
            "gene-disease pair.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        rows.shape.confidence,
        definition=FieldDefinition(
            "The confidence category the curation states for the "
            "gene-disease pair.",
        ),
        meaning=Omitted,
    )
    variant_consequence = computed_field(
        rows.shape.variant_consequence,
        definition=FieldDefinition(
            "The variant consequences the curation states for the entry, "
            "as the files' own semicolon-joined text.",
        ),
        meaning=Omitted,
    )
    molecular_mechanism = computed_field(
        rows.shape.molecular_mechanism,
        definition=FieldDefinition(
            "The molecular mechanism the curation states for the entry.",
        ),
        meaning=Omitted,
    )
    panel = computed_field(
        rows.shape.panel,
        definition=FieldDefinition(
            "The panel(s) the files state the entry belongs to, as one "
            "semicolon-joined text.",
        ),
        meaning=Omitted,
    )
    publications = computed_field(
        rows.shape.publications,
        definition=FieldDefinition(
            "The publications the curation cites for the entry, as the "
            "files' own text.",
        ),
        meaning=Omitted,
    )
