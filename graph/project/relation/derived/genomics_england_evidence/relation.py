"""The pinned PanelApp gene list's entries, keyed by a declared composition."""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions.model.public import Selection
from ekatlas.distribution.languages.expressions.service.public import (
    Operation,
)

from project.relation.source.panelapp_gene_list import PanelAppGeneRows

rows = PanelAppGeneRows.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class GenomicsEnglandEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="genomics_england_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene-in-panel entry the pinned PanelApp "
                    "gene list states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned PanelApp gene list's entries: every "
                    "gene the list states for each panel, with the evidence "
                    "tier, the panel version and status, the stated "
                    "phenotypes, the modes of inheritance and pathogenicity "
                    "and the stated identifiers the list gives the entry.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the gene symbol and the panel identifier joined "
                            "by a vertical bar — declared here, not an "
                            "accession the source states."
                        ),
                        Limitation(
                            "The file states rows for the 'red' tier — 8,807 "
                            "of its 31,665 rows — the tier the published "
                            "dataset excludes; this relation states what the "
                            "file states and applies no tier policy."
                        ),
                        Limitation(
                            "The phenotypes column is one semicolon-joined "
                            "text: the published dataset splits and repairs "
                            "phenotype strings into per-disease rows; this "
                            "relation splits none and repairs none, and "
                            "supplies no disease identity."
                        ),
                        Limitation(
                            "The panel version is the file's own text; the "
                            "published dataset excludes draft panels below a "
                            "version policy this relation does not restate, "
                            "and no such exclusion is applied here."
                        ),
                        Limitation(
                            "The tier and the mode columns are the file's own "
                            "vocabulary: the published dataset maps the tier "
                            "onto a ranking score; this relation states no "
                            "score."
                        ),
                        Limitation(
                            "The gene identity is the file's own symbol with "
                            "its stated Ensembl and HGNC strings: no mapping "
                            "is performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene stated for one panel; no two "
                        "rows share the gene symbol and panel identifier "
                        "composition."
                    ),
                    Claim(
                        "Every stated row carries the panel status 'PUBLIC'."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.symbol.apply(
            concat,
            value_expression("|"),
            rows.shape.panel_id.to_string(),
        ),
        definition=FieldDefinition(
            "The declared evidence key: the gene symbol and the panel "
            "identifier joined by a vertical bar.",
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        rows.shape.symbol,
        definition=FieldDefinition(
            "The gene symbol the file states for the entry.",
        ),
        meaning=Omitted,
    )
    panel_id = computed_field(
        rows.shape.panel_id,
        definition=FieldDefinition(
            "The PanelApp panel identifier the file states for the entry.",
        ),
        meaning=Omitted,
    )
    panel_name = computed_field(
        rows.shape.panel_name,
        definition=FieldDefinition(
            "The panel name the file states for the entry.",
        ),
        meaning=Omitted,
    )
    panel_version = computed_field(
        rows.shape.panel_version,
        definition=FieldDefinition(
            "The panel version the file states for the entry.",
        ),
        meaning=Omitted,
    )
    panel_status = computed_field(
        rows.shape.panel_status,
        definition=FieldDefinition(
            "The panel status the file states for the entry.",
        ),
        meaning=Omitted,
    )
    list_tier = computed_field(
        rows.shape.list_tier,
        definition=FieldDefinition(
            "The evidence tier the file states for the gene in the panel.",
        ),
        meaning=Omitted,
    )
    sources = computed_field(
        rows.shape.sources,
        definition=FieldDefinition(
            "The evidence sources the file states for the entry, as one "
            "semicolon-joined text.",
        ),
        meaning=Omitted,
    )
    mode_of_inheritance = computed_field(
        rows.shape.mode_of_inheritance,
        definition=FieldDefinition(
            "The mode of inheritance the file states for the entry.",
        ),
        meaning=Omitted,
    )
    mode_of_pathogenicity = computed_field(
        rows.shape.mode_of_pathogenicity,
        definition=FieldDefinition(
            "The mode of pathogenicity the file states for the entry.",
        ),
        meaning=Omitted,
    )
    ensembl_id_grch38 = computed_field(
        rows.shape.ensembl_id_grch38,
        definition=FieldDefinition(
            "The gene's Ensembl identifier on GRCh38 when the file states "
            "one.",
        ),
        meaning=Omitted,
    )
    hgnc = computed_field(
        rows.shape.hgnc,
        definition=FieldDefinition(
            "The gene's HGNC accession when the file states one.",
        ),
        meaning=Omitted,
    )
    biotype = computed_field(
        rows.shape.biotype,
        definition=FieldDefinition(
            "The gene biotype the file states for the entry.",
        ),
        meaning=Omitted,
    )
    phenotypes = computed_field(
        rows.shape.phenotypes,
        definition=FieldDefinition(
            "The phenotypes the file states for the entry, as one "
            "semicolon-joined text.",
        ),
        meaning=Omitted,
    )
    panel_types = computed_field(
        rows.shape.panel_types,
        definition=FieldDefinition(
            "The panel type the file states for the entry.",
        ),
        meaning=Omitted,
    )