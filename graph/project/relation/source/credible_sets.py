"""The credible sets the pinned validated index states."""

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

from project.asset.credible_set import CredibleSet


class CredibleSets(SourceRelation[CredibleSet]):
    options = SourceRelationOptions(
        name="credible_sets",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per credible set the pinned validated index "
                    "states"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the pinned validated credible-set index: every "
                    "credible set it states for a GWAS or molecular-QTL "
                    "study, with the locus, lead variant, fine-mapping "
                    "method, purity and quality-control flags the index "
                    "gives each set.",
                    limitations=(
                        Limitation(
                            "The index states no confidence class on any "
                            "row: the confidence column is null throughout, "
                            "and the confidence classes the published "
                            "dataset buckets the sets into are an "
                            "annotation step this mirror does not re-run."
                        ),
                        Limitation(
                            "The index states the study's own identifier "
                            "for each set and no study description: the "
                            "study index that would name a study's "
                            "diseases and publications is absent from this "
                            "mirror."
                        ),
                        Limitation(
                            "A set's ninety-five-percent coverage is the "
                            "fine-mapping sources' claim carried through "
                            "the upstream validation; nothing here "
                            "re-measures a set's coverage."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one credible set; no two rows state one "
                        "identifier."
                    ),
                    Claim(
                        "Every stated fine-mapping method is one of the "
                        "index's three: PICS, SuSiE or SuSiE-inf."
                    ),
                    Claim(
                        "The stated study types are the index's six: gwas, "
                        "eqtl, sqtl, tuqtl, sceqtl and pqtl."
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value=(
                "The identifier the index states as the set's key: the "
                "release's own md5 composition of its study, chromosome, "
                "locus bounds, lead variant and fine-mapping method."
            ),
            null_meaning="The index states no identifier for this row.",
        ),
        meaning=Omitted,
    )
    chromosome: Field[str] = field(
        name="chromosome",
        definition=FieldDefinition(
            value=(
                "The chromosome the index states for the set's locus."
            ),
            null_meaning="The index states no chromosome for this row.",
        ),
        meaning=Omitted,
    )
    locus_start: Field[int] = field(
        name="locusStart",
        definition=FieldDefinition(
            value=(
                "The start of the fine-mapped region the index states for "
                "the set."
            ),
            null_meaning=(
                "The index states no locus start for this row."
            ),
        ),
        meaning=Omitted,
    )
    locus_end: Field[int] = field(
        name="locusEnd",
        definition=FieldDefinition(
            value=(
                "The end of the fine-mapped region the index states for "
                "the set."
            ),
            null_meaning="The index states no locus end for this row.",
        ),
        meaning=Omitted,
    )
    study_id: Field[str] = field(
        name="studyId",
        definition=FieldDefinition(
            value=(
                "The identifier the index states for the study of the set: "
                "the study's own accession, as the index states it."
            ),
            null_meaning="The index states no study identifier for this row.",
        ),
        meaning=Omitted,
    )
    study_type: Field[str] = field(
        name="studyType",
        definition=FieldDefinition(
            value=(
                "The type of study the index states for the set: gwas or a "
                "molecular-QTL type."
            ),
            null_meaning="The index states no study type for this row.",
        ),
        meaning=Omitted,
    )
    lead_variant_id: Field[str] = field(
        name="leadVariantId",
        definition=FieldDefinition(
            value=(
                "The lead variant the index states for the set: the "
                "coordinate composition — chromosome, position, reference "
                "and alternate allele joined by underscores."
            ),
            null_meaning=(
                "The index states no lead variant for this row."
            ),
        ),
        meaning=Omitted,
    )
    fine_mapping_method: Field[str] = field(
        name="fineMappingMethod",
        definition=FieldDefinition(
            value=(
                "The fine-mapping method the index states for the set: "
                "PICS, SuSiE or SuSiE-inf."
            ),
            null_meaning=(
                "The index states no fine-mapping method for this row."
            ),
        ),
        meaning=Omitted,
    )
    log_bayes_factor: Field[float] = field(
        name="logBayesFactor",
        definition=FieldDefinition(
            value=(
                "The log Bayes factor the index states for the entire "
                "credible set."
            ),
            null_meaning=(
                "The index states no log Bayes factor for this set."
            ),
        ),
        meaning=Omitted,
    )
    confidence: Field[int] = field(
        name="confidence",
        definition=FieldDefinition(
            value=(
                "The confidence class the index states for the set, from "
                "its fine-mapping method and data."
            ),
            null_meaning=(
                "The index states no confidence class for this row — the "
                "column is null on every row the pinned index states."
            ),
        ),
        meaning=Omitted,
    )
    purity_mean_r2: Field[float] = field(
        name="purityMeanR2",
        definition=FieldDefinition(
            value=(
                "The mean pairwise LD r-squared between the variants of "
                "the credible set as the index states it."
            ),
            null_meaning=(
                "The index states no mean purity for this set."
            ),
        ),
        meaning=Omitted,
    )
    purity_min_r2: Field[float] = field(
        name="purityMinR2",
        definition=FieldDefinition(
            value=(
                "The minimum pairwise LD r-squared between the variants of "
                "the credible set as the index states it."
            ),
            null_meaning=(
                "The index states no minimum purity for this set."
            ),
        ),
        meaning=Omitted,
    )
    quality_controls: Field[Array[str]] = field(
        name="qualityControls",
        definition=FieldDefinition(
            value=(
                "The quality-control flags the index states for the set, "
                "as its own list of the index's own flag texts; an empty "
                "list states no flags."
            ),
            null_meaning=(
                "The index states no quality-control list for this row."
            ),
        ),
        meaning=Omitted,
    )