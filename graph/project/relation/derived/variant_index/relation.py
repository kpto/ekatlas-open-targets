"""The variant index: one row per distinct variant identifier the present sources name.

The row source stacks the three present variant sources, keeps only the rows
that name a variant identifier — the self-equality predicate is the plan's
statement of that scope, because the expression vocabulary has no null test —
and deduplicates the identifier. The three sources declare the same identifier
field over different assets; the cast bridges the nominal read, and the union
validates the structural shape agreement. The relation then reads the stated
coordinate composition into the chromosome, position and alleles it names; the
composition is declared here, and no source restates it as an identity.
"""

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

from project.relation.source.credible_set_variant_identifiers import (
    CredibleSetVariantIdentifiers,
)
from project.relation.source.eva_variant_identifiers import (
    EvaVariantIdentifiers,
)
from project.relation.source.uniprot_variant_identifiers import (
    UniProtVariantIdentifiers,
)

variant_rows = (
    UniProtVariantIdentifiers.row_source()
    .union(
        cast(
            RowSource[UniProtVariantIdentifiers],
            EvaVariantIdentifiers.row_source(),
        ),
    )
    .union(
        cast(
            RowSource[UniProtVariantIdentifiers],
            CredibleSetVariantIdentifiers.row_source(),
        ),
    )
    .where(
        lambda row: row.variant_id.alter_rows().drop_null()
        .equals(row.variant_id.alter_rows().drop_null())
    )
    .distinct()
)


class VariantIndex(DerivedRelation(variant_rows)):
    options = DerivedRelationOptions(
        name="variant_index",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per distinct variant identifier the present "
                    "variant sources jointly name"
                ),
                identity=(
                    "chromosome",
                    "position",
                    "reference_allele",
                    "alternate_allele",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the variant index's universe: every distinct "
                    "genomic location and its stated alleles that the present "
                    "variant sources jointly name, as the coordinate "
                    "composition the sources state them in.",
                    limitations=(
                        Limitation(
                            "The index carries no consequence, predictor, "
                            "frequency or cross-reference annotation: the "
                            "release's VEP cache and predictor assets are "
                            "absent from this mirror, so the annotation the "
                            "published variant dataset carries cannot be "
                            "re-derived here."
                        ),
                        Limitation(
                            "The pharmacogenomics variant rows are outside "
                            "the index: they derive from a transformation of "
                            "the ClinPGx annotations that this slice does not "
                            "re-run."
                        ),
                        Limitation(
                            "The coordinate composition assumes a chromosome "
                            "name that holds no underscore; the sources name "
                            "four scaffold-contig identifiers that violate "
                            "it, and their parts are not a trustworthy "
                            "location and allele statement."
                        ),
                        Limitation(
                            "The key is a coordinate composition, not an "
                            "rsID and not HGVS; it is declared here, and the "
                            "sources state the composition as one identifier "
                            "string."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one distinct genomic location with its "
                        "stated alleles, named by the coordinate composition "
                        "the sources state."
                    ),
                    Claim(
                        "A row enters the index only where a source names a "
                        "variant identifier."
                    ),
                ),
            ),
        ),
    )

    variant_id = computed_field(
        variant_rows.shape.variant_id,
        definition=FieldDefinition(
            "The variant identifier the sources state as the coordinate "
            "composition: chromosome, position, reference and alternate "
            "allele joined by underscores.",
        ),
        meaning=Omitted,
    )
    chromosome = computed_field(
        variant_rows.shape.variant_id.alter_rows().drop_null()
        .before_separator("_"),
        definition=FieldDefinition(
            "The chromosome the identifier states before its first "
            "underscore.",
        ),
        meaning=Omitted,
    )
    position = computed_field(
        variant_rows.shape.variant_id.alter_rows().drop_null()
        .after_separator("_").before_separator("_"),
        definition=FieldDefinition(
            "The genomic position the identifier states between its first "
            "and second underscores.",
        ),
        meaning=Omitted,
    )
    reference_allele = computed_field(
        variant_rows.shape.variant_id.alter_rows().drop_null()
        .after_separator("_", 2).before_separator("_"),
        definition=FieldDefinition(
            "The reference allele the identifier states between its second "
            "and third underscores.",
        ),
        meaning=Omitted,
    )
    alternate_allele = computed_field(
        variant_rows.shape.variant_id.alter_rows().drop_null()
        .after_separator("_", 3),
        definition=FieldDefinition(
            "The alternate allele the identifier states after its third "
            "underscore.",
        ),
        meaning=Omitted,
    )