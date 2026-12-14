from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
)

from project.graph.variant.member_of__credible_set import MemberOfEdge
from project.relation.source.credible_set_variant_memberships import (
    CredibleSetVariantMemberships,
)


credible_set_membership_binding = edge_binding(
    target=MemberOfEdge,
    rows=CredibleSetVariantMemberships.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.variant_id.alter_rows().drop_null()
        .append("::")
        .append(row.credible_set_id.alter_rows().drop_null()),
        source_build_key=row.variant_id.alter_rows().drop_null(),
        target_build_key=row.credible_set_id.alter_rows().drop_null(),
        properties=MemberOfEdge(
            p_value_mantissa=row.p_value_mantissa,
            p_value_exponent=row.p_value_exponent,
            effect_allele_frequency=row.effect_allele_frequency,
            sample_size=row.sample_size,
            reported_beta=row.reported_beta,
            reported_standard_error=row.reported_standard_error,
            posterior_probability=row.posterior_probability,
            log_bayes_factor=row.log_bayes_factor,
            r2_overall=row.r2_overall,
            conditional_beta=row.conditional_beta,
            conditional_standard_error=row.conditional_standard_error,
            rescaled_abs_beta=row.rescaled_abs_beta,
            rescaled_standard_error=row.rescaled_standard_error,
            rescaled_direction=row.rescaled_direction,
            quality_controls=row.quality_controls,
        ),
    ),
    name="validated_credible_set_memberships",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The credible_set_variant_memberships relation fulfils the "
                "membership use as the platform's record of which variants "
                "belong to which credible set: each stated membership "
                "supplies one edge from the variant record to the "
                "credible-set record, keyed by the pair of stated "
                "identifiers and carrying the association statistics the "
                "index states for the pair, covering every membership the "
                "pinned index states; both endpoints resolve — the "
                "variant index is the union of these identifiers and every "
                "stated set identifier is a stated set.",
                limitations=(
                    Limitation(
                        "The published credible-set variant dataset "
                        "carries the same 141,221,750 memberships; but it "
                        "holds 35,042,254 rescaled effect sizes while the "
                        "pinned index states none, and it states the "
                        "effect allele frequency on 15,657,226 more rows "
                        "through the variant index's gnomAD join this "
                        "mirror does not re-run."
                    ),
                    Limitation(
                        "The index states no sample size for 129,271,853 "
                        "memberships and no effect allele frequency for "
                        "109,092,013; those columns are as sparse as the "
                        "pinned index states them, not as sparse as this "
                        "binding leaves them."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One stated membership produces one membership edge."
                ),
            ),
        ),
    ),
)