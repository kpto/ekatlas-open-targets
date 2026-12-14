"""The edge from a variant record to the credible set it is a member of."""

from ekatlas import (
    Array,
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    PropertySlot,
    Purpose,
    property,
)

from project.graph.credible_set.node import CredibleSetNode
from project.graph.variant.node import VariantNode


class MemberOfEdge(Edge[VariantNode, CredibleSetNode]):

    p_value_mantissa: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The mantissa of the membership's association p-value "
                    "as the index states it; null where the index states "
                    "no p-value for the membership.",
                ),
            ),
        ),
    )
    p_value_exponent: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The exponent of the membership's association p-value "
                    "as the index states it; null where the index states "
                    "no p-value for the membership.",
                ),
            ),
        ),
    )
    effect_allele_frequency: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The frequency of the effect allele the index states "
                    "for the membership, from the study or otherwise from "
                    "gnomAD for the study populations; null where neither "
                    "states one.",
                ),
            ),
        ),
    )
    sample_size: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The sample size of the variant's association as the "
                    "index states it; null where the index states none.",
                ),
            ),
        ),
    )
    reported_beta: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The effect size of the variant as reported by the "
                    "study, as the index states it; null where the index "
                    "states none.",
                ),
            ),
        ),
    )
    reported_standard_error: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The standard error of the reported effect size as the "
                    "index states it; null where the index states none.",
                ),
            ),
        ),
    )
    posterior_probability: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The posterior inclusion probability of the variant in "
                    "the credible set; every stated membership carries "
                    "one.",
                ),
            ),
        ),
    )
    log_bayes_factor: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The log Bayes factor of the variant as the index "
                    "states it; null where the index states none.",
                ),
            ),
        ),
    )
    r2_overall: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The LD r-squared between the variant and the "
                    "credible set's lead variant as the index states it; "
                    "null where the index states none.",
                ),
            ),
        ),
    )
    conditional_beta: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The effect size of the variant conditional on the "
                    "other signals of the locus as the index states it; "
                    "null where the index states none.",
                ),
            ),
        ),
    )
    conditional_standard_error: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The standard error of the conditional effect size as "
                    "the index states it; null where the index states "
                    "none.",
                ),
            ),
        ),
    )
    rescaled_abs_beta: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The absolute effect size rescaled to the standard "
                    "deviation of a quantitative trait or the log odds of "
                    "a binary trait; null where the index states none — "
                    "the pinned index states none on every row.",
                ),
            ),
        ),
    )
    rescaled_standard_error: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The standard error of the rescaled effect size as the "
                    "index states it; null where the index states none — "
                    "the pinned index states none on every row.",
                ),
            ),
        ),
    )
    rescaled_direction: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The direction of the rescaled effect relative to the "
                    "effect allele — 1 or -1 — as the index states it; "
                    "null where the index states none, and the pinned "
                    "index states none on every row.",
                ),
            ),
        ),
    )
    quality_controls: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The quality-control flags the index states for the "
                    "membership, as its own list of the index's own flag "
                    "texts.",
                ),
            ),
        ),
    )

    options = EdgeOptions(
        name="variant_member_of_credible_set",
        annotations=(EdgeLabel("MEMBER_OF"),),
        meaning=Meaning(
            purpose=Purpose(
                "Carry the pinned validated index's variant memberships as "
                "the platform's record of which variants belong to which "
                "credible set: one edge from a variant record to the "
                "credible-set record it is a member of, carrying the "
                "association statistics, posterior probability, allele "
                "frequency and quality-control flags the index states for "
                "the pair.",
                limitations=(
                    Limitation(
                        "The edge states the membership as the validated "
                        "index states it: the rescaled effect sizes are "
                        "null on every row the index states, and the "
                        "rescaled values and the allele-frequency join the "
                        "published dataset carries are annotation this "
                        "mirror does not re-run."
                    ),
                    Limitation(
                        "Membership is a fine-mapping statement about "
                        "candidate regions, not a causal, mechanistic or "
                        "clinical claim: the edge asserts no disease and "
                        "no direction of effect the index does not state."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One stated membership produces one edge from the "
                    "variant record to the credible-set record it names, "
                    "keyed by the pair of stated identifiers."
                ),
            ),
        ),
    )