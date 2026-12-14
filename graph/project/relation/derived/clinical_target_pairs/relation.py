"""The target-drug pairs the platform's mechanism and clinical-report relations jointly state."""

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

from project.relation.derived.clinical_target_pairs._stage import (
    pair_rows,
)


class ClinicalTargetPairs(DerivedRelation(pair_rows)):
    options = DerivedRelationOptions(
        name="clinical_target_pairs",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per drug-target pair the pinned mechanism "
                    "candidates state for a drug the pinned clinical-report "
                    "mapping also links to a study"
                ),
                identity=("drug_id", "target_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the target-drug pairs the platform's own "
                    "relations support: every drug-target pair the pinned "
                    "mechanism candidates state for a drug that the pinned "
                    "clinical-report mapping also links to a study, with "
                    "the deduplicated diseases and studies the mapping's "
                    "links state for that drug.",
                    limitations=(
                        Limitation(
                            "The drug-to-target attribution comes from the "
                            "candidate mechanism regime — the pre-gate "
                            "trial-and-literature extraction this graph "
                            "declares — not from the release's published "
                            "mechanism dataset, which gates candidates by "
                            "confidence and stage policy and mixes in the "
                            "curated ChEMBL regime this graph does not "
                            "decode; the two are different claims."
                        ),
                        Limitation(
                            "The release's clinical-target dataset carries a "
                            "maximum clinical stage ranked from each drug's "
                            "reports by a stage-rank table in which "
                            "withdrawal counts as the most advanced state "
                            "and the drug-level rank is joined back per "
                            "pair; that ranking is policy the staged assets "
                            "do not state, is not re-derived here, and this "
                            "relation states no maximum stage."
                        ),
                        Limitation(
                            "The release applies quality-control exclusions "
                            "and a link-confidence threshold to the reports "
                            "behind its pairs; the mirror applies none, so "
                            "pairs the release would exclude may appear "
                            "here and the two pair sets are not "
                            "reconciled."
                        ),
                        Limitation(
                            "The release keys a pair by a hash of the two "
                            "accessions concatenated without separator; the "
                            "identity here is the declared pair of the "
                            "ChEMBL drug accession and the Ensembl gene "
                            "accession the relations state."
                        ),
                        Limitation(
                            "Of the 18,475 drug-target pairs the pinned "
                            "mechanism candidates state, 10,759 have at "
                            "least one clinical-report mapping link and are "
                            "stated; the other 7,716 pairs state no mapping "
                            "link and are absent, not empty. The release "
                            "publishes 17,280 pairs."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one drug-target pair with the "
                        "deduplicated diseases and studies the mapping's "
                        "links state for its drug; no two rows share the "
                        "drug and target accessions."
                    ),
                    Claim(
                        "Every row's drug is stated by at least one "
                        "clinical-report mapping link, and every stated "
                        "disease and study is one the mapping states for "
                        "that drug."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        pair_rows.shape.drug_id,
        definition=FieldDefinition(
            "The ChEMBL drug accession the mechanism candidates and the "
            "mapping state for the pair.",
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        pair_rows.shape.target_id,
        definition=FieldDefinition(
            "The Ensembl gene accession the mechanism candidates state for "
            "the pair's target.",
        ),
        meaning=Omitted,
    )
    diseases = computed_field(
        pair_rows.shape.diseases,
        definition=FieldDefinition(
            "The deduplicated disease accessions the mapping's links state "
            "for the pair's drug.",
        ),
        meaning=Omitted,
    )
    studies = computed_field(
        pair_rows.shape.studies,
        definition=FieldDefinition(
            "The deduplicated study identifiers the mapping's links state "
            "for the pair's drug.",
        ),
        meaning=Omitted,
    )
