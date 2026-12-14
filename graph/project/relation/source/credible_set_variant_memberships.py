"""The variant memberships the pinned validated credible-set variant index states."""

from ekatlas import (
    Array,
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.credible_set_variant import CredibleSetVariant


class CredibleSetVariantMemberships(SourceRelation[CredibleSetVariant]):
    options = SourceRelationOptions(
        name="credible_set_variant_memberships",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per variant the pinned validated credible-set "
                    "variant index states as a member of one credible set"
                ),
                identity=("credibleSetId", "variantId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned validated credible-set variant "
                    "index: every variant membership the index states for "
                    "a credible set, with the association statistics, "
                    "posterior probability, allele frequency and "
                    "quality-control flags the index gives each "
                    "membership.",
                    limitations=(
                        Limitation(
                            "The index states no rescaled effect size on "
                            "any row: the three rescaled columns are null "
                            "throughout, and the rescaled values the "
                            "published dataset carries are an annotation "
                            "step this mirror does not re-run."
                        ),
                        Limitation(
                            "The index states the effect allele frequency "
                            "where the study or gnomAD gives it and none "
                            "where neither does; the variant index's "
                            "gnomAD join that the published dataset uses "
                            "to fill more of them is not re-run here."
                        ),
                        Limitation(
                            "The index states a reported effect size and a "
                            "conditional effect size as separate columns "
                            "for the same membership; it settles neither "
                            "which one states the membership's effect nor "
                            "when to prefer either."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one variant's membership of one "
                        "credible set; no two rows state the same set and "
                        "variant pair."
                    ),
                    Claim(
                        "Every stated membership names its credible set "
                        "and its variant identifier; a variant identifier "
                        "is the coordinate composition — chromosome, "
                        "position, reference and alternate allele joined "
                        "by underscores."
                    ),
                    Claim(
                        "Every stated membership names its posterior "
                        "inclusion probability in the credible set."
                    ),
                ),
            ),
        ),
    )

    credible_set_id: Field[str] = field(
        name="credibleSetId",
        definition=FieldDefinition(
            value=(
                "The identifier of the credible set the membership is of: "
                "the key the validated credible-set index states for the "
                "set."
            ),
            null_meaning=(
                "The index states no credible-set identifier for this row."
            ),
        ),
        meaning=Omitted,
    )
    variant_id: Field[str] = field(
        name="variantId",
        definition=FieldDefinition(
            value=(
                "The variant identifier the index states: the coordinate "
                "composition — chromosome, position, reference and "
                "alternate allele joined by underscores."
            ),
            null_meaning="The index states no variant identifier for this row.",
        ),
        meaning=Omitted,
    )
    p_value_mantissa: Field[float] = field(
        name="pValueMantissa",
        definition=FieldDefinition(
            value=(
                "The mantissa of the variant's association p-value as the "
                "index states it."
            ),
            null_meaning=(
                "The index states no p-value mantissa for this membership."
            ),
        ),
        meaning=Omitted,
    )
    p_value_exponent: Field[int] = field(
        name="pValueExponent",
        definition=FieldDefinition(
            value=(
                "The exponent of the variant's association p-value as the "
                "index states it."
            ),
            null_meaning=(
                "The index states no p-value exponent for this membership."
            ),
        ),
        meaning=Omitted,
    )
    effect_allele_frequency: Field[float] = field(
        name="effectAlleleFrequency",
        definition=FieldDefinition(
            value=(
                "The frequency of the effect allele the index states for "
                "the membership, from the study or otherwise from gnomAD "
                "for the study populations."
            ),
            null_meaning=(
                "The index states no effect allele frequency for this "
                "membership."
            ),
        ),
        meaning=Omitted,
    )
    sample_size: Field[int] = field(
        name="sampleSize",
        definition=FieldDefinition(
            value=(
                "The sample size of the variant's association as the index "
                "states it."
            ),
            null_meaning=(
                "The index states no sample size for this membership."
            ),
        ),
        meaning=Omitted,
    )
    reported_beta: Field[float] = field(
        name="reportedBeta",
        definition=FieldDefinition(
            value=(
                "The effect size of the variant as reported by the study, "
                "as the index states it."
            ),
            null_meaning=(
                "The index states no reported effect size for this "
                "membership."
            ),
        ),
        meaning=Omitted,
    )
    reported_standard_error: Field[float] = field(
        name="reportedStandardError",
        definition=FieldDefinition(
            value=(
                "The standard error of the reported effect size as the "
                "index states it."
            ),
            null_meaning=(
                "The index states no reported standard error for this "
                "membership."
            ),
        ),
        meaning=Omitted,
    )
    posterior_probability: Field[float] = field(
        name="posteriorProbability",
        definition=FieldDefinition(
            value=(
                "The posterior inclusion probability of the variant in the "
                "credible set as the index states it."
            ),
            null_meaning=(
                "The index states no posterior probability for this "
                "membership."
            ),
        ),
        meaning=Omitted,
    )
    log_bayes_factor: Field[float] = field(
        name="logBayesFactor",
        definition=FieldDefinition(
            value=(
                "The log Bayes factor of the variant as the index states "
                "it."
            ),
            null_meaning=(
                "The index states no log Bayes factor for this membership."
            ),
        ),
        meaning=Omitted,
    )
    r2_overall: Field[float] = field(
        name="r2Overall",
        definition=FieldDefinition(
            value=(
                "The LD r-squared between the variant and the credible "
                "set's lead variant as the index states it."
            ),
            null_meaning=(
                "The index states no LD r-squared for this membership."
            ),
        ),
        meaning=Omitted,
    )
    conditional_beta: Field[float] = field(
        name="conditionalBeta",
        definition=FieldDefinition(
            value=(
                "The effect size of the variant conditional on the other "
                "signals of the locus as the index states it."
            ),
            null_meaning=(
                "The index states no conditional effect size for this "
                "membership."
            ),
        ),
        meaning=Omitted,
    )
    conditional_standard_error: Field[float] = field(
        name="conditionalStandardError",
        definition=FieldDefinition(
            value=(
                "The standard error of the conditional effect size as the "
                "index states it."
            ),
            null_meaning=(
                "The index states no conditional standard error for this "
                "membership."
            ),
        ),
        meaning=Omitted,
    )
    rescaled_abs_beta: Field[float] = field(
        name="rescaledAbsBeta",
        definition=FieldDefinition(
            value=(
                "The absolute effect size rescaled to the standard "
                "deviation of a quantitative trait or the log odds of a "
                "binary trait as the index states it."
            ),
            null_meaning=(
                "The index states no rescaled absolute effect size for "
                "this membership — the column is null on every row the "
                "pinned index states."
            ),
        ),
        meaning=Omitted,
    )
    rescaled_standard_error: Field[float] = field(
        name="rescaledStandardError",
        definition=FieldDefinition(
            value=(
                "The standard error of the rescaled effect size as the "
                "index states it."
            ),
            null_meaning=(
                "The index states no rescaled standard error for this "
                "membership — the column is null on every row the pinned "
                "index states."
            ),
        ),
        meaning=Omitted,
    )
    rescaled_direction: Field[int] = field(
        name="rescaledDirection",
        definition=FieldDefinition(
            value=(
                "The direction of the rescaled effect relative to the "
                "effect allele — 1 or -1 — as the index states it."
            ),
            null_meaning=(
                "The index states no rescaled direction for this "
                "membership — the column is null on every row the pinned "
                "index states."
            ),
        ),
        meaning=Omitted,
    )
    quality_controls: Field[Array[str]] = field(
        name="qualityControls",
        definition=FieldDefinition(
            value=(
                "The quality-control flags the index states for the "
                "membership, as its own list of the index's own flag "
                "texts, including the origin of its allele frequency and "
                "of its rescaled direction; an empty list states no flags."
            ),
            null_meaning=(
                "The index states no quality-control list for this row."
            ),
        ),
        meaning=Omitted,
    )