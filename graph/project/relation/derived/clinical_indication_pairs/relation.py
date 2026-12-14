"""The drug-disease pairs the pinned clinical-report mapping's links support."""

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
    computed_field,
)

from project.relation.derived.clinical_indication_pairs._stage import (
    pair_rows,
)


class ClinicalIndicationPairs(DerivedRelation(pair_rows)):
    options = DerivedRelationOptions(
        name="clinical_indication_pairs",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per drug-disease pair the pinned "
                    "clinical-report mapping's links support"
                ),
                identity=("drug_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the drug-disease pairs the release's "
                    "clinical reports support through the pinned mapping: "
                    "every pair the mapping states at least one study "
                    "link for, with the deduplicated studies whose links "
                    "support each pair.",
                    limitations=(
                        Limitation(
                            "The mapping is the release pipeline's own "
                            "resolution of clinical-report drugs and "
                            "diseases; the trial texts and name mining "
                            "behind that resolution are not re-derived "
                            "here."
                        ),
                        Limitation(
                            "The release's indication dataset additionally "
                            "excludes reports carrying quality-control "
                            "flags and ranks each pair by a clinical-stage "
                            "table; neither the quality controls nor the "
                            "stage-rank policy is derivable from the "
                            "staged assets, so this relation states no "
                            "maximum stage and excludes no pair."
                        ),
                        Limitation(
                            "The release publishes 67,972 indication pairs "
                            "drawn from all providers' reports; this "
                            "relation states the 52,161 pairs the pinned "
                            "mapping's links support. Providers the mirror "
                            "stages unreadably (the EMA workbook, the PMDA "
                            "document) and the release's report filters "
                            "are absent, and the two counts are not "
                            "reconciled."
                        ),
                        Limitation(
                            "The release keys an indication pair by a hash "
                            "of the two accessions; the identity here is "
                            "the declared composition of the ChEMBL drug "
                            "accession and the disease accession the "
                            "mapping states."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one drug-disease pair with the "
                        "deduplicated studies the mapping's links support "
                        "for it; no two rows share the drug and disease "
                        "accessions."
                    ),
                    Claim(
                        "The mapping states no null drug or disease "
                        "accession on any link, so every pair row states "
                        "both identities."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        pair_rows.shape.drug_id,
        definition=FieldDefinition(
            "The ChEMBL drug accession the mapping's links state for the "
            "pair.",
        ),
        meaning=Omitted,
    )
    disease_id = computed_field(
        pair_rows.shape.disease_id,
        definition=FieldDefinition(
            "The disease accession the mapping's links state for the "
            "pair.",
        ),
        meaning=Omitted,
    )
    studies = computed_field(
        pair_rows.shape.studies,
        definition=FieldDefinition(
            "The deduplicated study identifiers whose links support the "
            "pair.",
        ),
        meaning=Omitted,
    )
