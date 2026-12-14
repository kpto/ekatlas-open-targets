"""The pinned UniProt literature file's statements, keyed by a declared composition."""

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

from project.relation.source.uniprot_literature_evidence_rows import (
    UniProtLiteratureEvidenceRows,
)

rows = UniProtLiteratureEvidenceRows.row_source()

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


class UniProtLiteratureEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="uniprot_literature_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per curated statement the pinned UniProt "
                    "literature file states for a protein and a disease"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned UniProt literature file's curated "
                    "protein-disease statements: every statement the file "
                    "gives for a protein and a disease — the confidence "
                    "category and the cited publications the file gives "
                    "each statement.",
                    limitations=(
                        Limitation(
                            "The file states no row identifier: the "
                            "evidence key is the composition this relation "
                            "declares — the protein accession, mapped "
                            "disease identifier, source disease identifier "
                            "and disease label joined by vertical bars — "
                            "declared here, not an accession the source "
                            "states."
                        ),
                        Limitation(
                            "The disease label is part of the identity "
                            "because the curation states different labels "
                            "for one source disease identifier: measured "
                            "on the pinned file, 60 groups of 2 to 3 rows "
                            "(122 rows) share the three-part composition "
                            "without the label and are distinguished only "
                            "by it, and 116 source disease identifiers "
                            "carry more than one label; a re-wording of a "
                            "label would name a different key."
                        ),
                        Limitation(
                            "The mapped disease identifier is absent from "
                            "997 rows; a missing part contributes nothing "
                            "to the composition, so those rows' keys name "
                            "less than the full composition."
                        ),
                        Limitation(
                            "The file states no score: mapping the "
                            "confidence category onto a bounded ranking "
                            "score is a policy the file does not state, "
                            "and this relation declares none. The "
                            "confidence column states two values — 'high' "
                            "on 7,065 rows and 'medium' on 632."
                        ),
                        Limitation(
                            "The target modulation column states one "
                            "constant value, 'up_or_down', on every row: a "
                            "field that varies not at all states no "
                            "modulation for any statement."
                        ),
                        Limitation(
                            "The file states no direction of effect, on "
                            "the trait or on the target: nothing here "
                            "supplies one."
                        ),
                        Limitation(
                            "The cited publications are absent or empty on "
                            "70 rows; the publication list is a collected "
                            "set over the statement, not part of its "
                            "identity."
                        ),
                        Limitation(
                            "The protein and disease identities are the "
                            "file's own UniProt, OMIM and mapped "
                            "identifier strings, resolved by an upstream "
                            "curation export outside the pinned inputs; no "
                            "mapping is performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curated statement the pinned file "
                        "states for a protein and a disease; no two rows "
                        "share the declared composition."
                    ),
                ),
            ),
        ),
    )

    evidence_key = computed_field(
        rows.shape.target_from_source_id.apply(
            concat,
            value_expression("|"),
            rows.shape.disease_from_source_mapped_id,
            value_expression("|"),
            rows.shape.disease_from_source_id,
            value_expression("|"),
            rows.shape.disease_from_source,
        ),
        definition=FieldDefinition(
            "The declared evidence key: the protein accession, mapped "
            "disease identifier, source disease identifier and disease "
            "label joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        rows.shape.confidence,
        definition=FieldDefinition(
            "The confidence category the curation states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    datasource_id = computed_field(
        rows.shape.datasource_id,
        definition=FieldDefinition(
            "The datasource label the file states for the statement.",
        ),
        meaning=Omitted,
    )
    datatype_id = computed_field(
        rows.shape.datatype_id,
        definition=FieldDefinition(
            "The datatype the file states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source = computed_field(
        rows.shape.disease_from_source,
        definition=FieldDefinition(
            "The disease label the curation states for the statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source_id = computed_field(
        rows.shape.disease_from_source_id,
        definition=FieldDefinition(
            "The source disease identifier the curation states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    disease_from_source_mapped_id = computed_field(
        rows.shape.disease_from_source_mapped_id,
        definition=FieldDefinition(
            "The mapped disease identifier the file states for the "
            "statement.",
        ),
        meaning=Omitted,
    )
    literature = computed_field(
        rows.shape.literature,
        definition=FieldDefinition(
            "The publication identifiers the curation cites for the "
            "statement, as its own list.",
        ),
        meaning=Omitted,
    )
    target_from_source_id = computed_field(
        rows.shape.target_from_source_id,
        definition=FieldDefinition(
            "The UniProt accession the curation states for the target "
            "protein.",
        ),
        meaning=Omitted,
    )
    target_modulation = computed_field(
        rows.shape.target_modulation,
        definition=FieldDefinition(
            "The target modulation the curation states for the statement; "
            "every stated row carries the same value.",
        ),
        meaning=Omitted,
    )
