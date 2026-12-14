"""The pinned UniProt variants file's evidence rows, keyed by a declared composition."""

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

from project.relation.source.uniprot_variant_evidence_rows import (
    UniProtVariantEvidenceRows,
)

rows = UniProtVariantEvidenceRows.row_source().distinct()

concat: Operation[
    [
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
        Selection[Nullable[str]],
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


class UniProtVariantEvidence(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="uniprot_variant_evidence",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct evidence row the pinned UniProt "
                    "variants file states, each statement once"
                ),
                identity=("evidence_key",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned UniProt variants file's curated "
                    "variant-disease evidence: every distinct statement the "
                    "file gives for a protein, a disease and a variant — the "
                    "confidence, the target modulation and the cited "
                    "publications the file gives each statement, each "
                    "statement once.",
                    limitations=(
                        Limitation(
                            "The file repeats rows verbatim: its 47,867 rows "
                            "state 39,844 distinct rows, and this relation "
                            "states each distinct statement once."
                        ),
                        Limitation(
                            "The file states no row identifier: the evidence "
                            "key is the composition this relation declares — "
                            "the protein accession, mapped MONDO identifier, "
                            "source disease identifier, variant identifier, "
                            "rs identifier and cited publications joined by "
                            "vertical bars — declared here, not an accession "
                            "the source states."
                        ),
                        Limitation(
                            "Measured on the distinct rows, the composition "
                            "names 39,817 of the 39,844: 27 rows share a "
                            "composition with another row and the file states "
                            "no tie-breaker."
                        ),
                        Limitation(
                            "The mapped MONDO identifier is absent from "
                            "3,808 rows, the variant identifier from 13,699 "
                            "rows and the rs identifier from 13,593 rows; a "
                            "missing part contributes nothing to the "
                            "composition."
                        ),
                        Limitation(
                            "The file states no score: mapping the "
                            "confidence category onto a bounded ranking score "
                            "is a policy the file does not state, and this "
                            "relation declares none. The confidence column "
                            "states two values — 'high' on 46,842 rows and "
                            "'medium' on 1,025."
                        ),
                        Limitation(
                            "The target modulation column states one constant "
                            "value, 'up_or_down', on every row: a field that "
                            "varies not at all states no modulation for any "
                            "statement."
                        ),
                        Limitation(
                            "The file states no direction of effect, on the "
                            "trait or on the target: nothing here supplies "
                            "one."
                        ),
                        Limitation(
                            "The protein and disease identities are the "
                            "file's own UniProt and MONDO strings, resolved "
                            "by an upstream curation export outside the "
                            "pinned inputs; no mapping is performed here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one distinct evidence statement the "
                        "pinned file states for a protein, a disease and a "
                        "variant; no two rows state the same statement "
                        "twice."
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
            rows.shape.variant_id,
            value_expression("|"),
            rows.shape.variant_rs_id,
            value_expression("|"),
            rows.shape.literature.alter_rows().drop_null().concat(","),
        ),
        definition=FieldDefinition(
            "The declared evidence key: the protein accession, mapped MONDO "
            "identifier, source disease identifier, variant identifier, rs "
            "identifier and cited publications joined by vertical bars.",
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
    confidence = computed_field(
        rows.shape.confidence,
        definition=FieldDefinition(
            "The confidence category the curation states for the statement.",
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
            "The mapped MONDO disease identifier the file states for the "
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
    variant_id = computed_field(
        rows.shape.variant_id,
        definition=FieldDefinition(
            "The coordinate-composition variant identifier the file states "
            "for the statement.",
        ),
        meaning=Omitted,
    )
    variant_rs_id = computed_field(
        rows.shape.variant_rs_id,
        definition=FieldDefinition(
            "The dbSNP rs identifier the file states for the statement.",
        ),
        meaning=Omitted,
    )