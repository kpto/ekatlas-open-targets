"""The ClinGen download's curated gene-disease validity evidence slice."""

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

from project.relation.source.clingen_rows import ClingenRows

rows = ClingenRows.row_source()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
    ],
    Nullable[str],
] = Operation(DEFAULT_OPERATIONS["concat"])


class ClingenEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="clingen_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per curated gene-disease classification entry "
                    "the pinned ClinGen download states"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the ClinGen gene-disease validity statements: every "
                    "curation entry the pinned download states — the gene, "
                    "the disease it is curated against, the classification, "
                    "the expert panel, the mode of inheritance and the "
                    "classification date the file gives it.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the gene symbol, the disease's MONDO identifier, "
                            "the expert panel and the mode of inheritance "
                            "joined by vertical bars — declared here, not an "
                            "accession the source states; a change to any part "
                            "names a different entry."
                        ),
                        Limitation(
                            "The classification vocabulary states refutations "
                            "and disputes on the same footing as positive "
                            "validity: a 'Refuted', 'Disputed' or 'No Known "
                            "Disease Relationship' entry is the curation "
                            "stating the relationship is absent or contested, "
                            "and this relation states the classification as "
                            "the file writes it, so a reader who reads a "
                            "record as support must read the classification "
                            "themselves."
                        ),
                        Limitation(
                            "The release maps each classification onto a "
                            "bounded ranking score, giving refuted, disputed "
                            "and no-known-relationship entries the same 0.01 "
                            "floor as weak positive evidence; that score "
                            "policy is stated nowhere in the file and is not "
                            "reproduced here — this relation states no score."
                        ),
                        Limitation(
                            "The gene is named by the file's symbol: the "
                            "file's own HGNC identifier column is declared and "
                            "stated, but no Ensembl resolution is performed "
                            "here, and nothing here supplies a platform target "
                            "identity."
                        ),
                        Limitation(
                            "The disease is stated by its label and MONDO "
                            "identifier: mapping it into the platform's "
                            "disease namespace is not performed here, and "
                            "nothing here supplies a disease identity."
                        ),
                        Limitation(
                            "The expert panel is the GCEP column's name and "
                            "the classification date is the file's own "
                            "timestamp text: the file states no study "
                            "accession, and no zone is parsed from the date "
                            "here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curation entry the pinned download "
                        "states; no two rows share the gene symbol, MONDO "
                        "identifier, expert panel and mode of inheritance "
                        "composition."
                    ),
                    Claim(
                        "The classifications the file states include "
                        "refutations, disputes and no-known-relationship "
                        "entries, not only positive validity statements."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.gene_symbol.apply(
            concat,
            value_expression("|"),
            rows.shape.disease_mondo_id,
            value_expression("|"),
            rows.shape.gcep,
            value_expression("|"),
            rows.shape.moi,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the gene symbol, the disease's MONDO "
            "identifier, the expert panel and the mode of inheritance joined "
            "by vertical bars.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.gene_symbol,
        definition=FieldDefinition(
            "The gene symbol the file states for the entry.",
        ),
        meaning=Omitted,
    )
    gene_hgnc_id = computed_field(
        rows.shape.gene_hgnc_id,
        definition=FieldDefinition(
            "The gene's HGNC identifier as the file states it.",
        ),
        meaning=Omitted,
    )
    disease_label = computed_field(
        rows.shape.disease_label,
        definition=FieldDefinition(
            "The disease name the file states for the entry.",
        ),
        meaning=Omitted,
    )
    disease_mondo_id = computed_field(
        rows.shape.disease_mondo_id,
        definition=FieldDefinition(
            "The disease's MONDO identifier as the file states it.",
        ),
        meaning=Omitted,
    )
    moi = computed_field(
        rows.shape.moi,
        definition=FieldDefinition(
            "The mode of inheritance the file states for the pair.",
        ),
        meaning=Omitted,
    )
    sop = computed_field(
        rows.shape.sop,
        definition=FieldDefinition(
            "The SOP the file states for the entry.",
        ),
        meaning=Omitted,
    )
    classification = computed_field(
        rows.shape.classification,
        definition=FieldDefinition(
            "The gene-disease validity classification the curation states, in "
            "ClinGen's own vocabulary.",
        ),
        meaning=Omitted,
    )
    online_report = computed_field(
        rows.shape.online_report,
        definition=FieldDefinition(
            "The online report the file states for the curation.",
        ),
        meaning=Omitted,
    )
    classification_date = computed_field(
        rows.shape.classification_date,
        definition=FieldDefinition(
            "The classification date as the file's own timestamp text.",
        ),
        meaning=Omitted,
    )
    gcep = computed_field(
        rows.shape.gcep,
        definition=FieldDefinition(
            "The gene curation expert panel the file states for the entry.",
        ),
        meaning=Omitted,
    )
