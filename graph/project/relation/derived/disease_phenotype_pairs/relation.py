"""The platform's disease-phenotype association index."""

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
    Operation,
    Omitted,
    Purpose,
    Selection,
    computed_field,
    value_expression,
)

from project.relation.derived.disease_phenotype_pairs._stage import pair_rows

join_pair: Operation[
    [Selection[str], Selection[str], Selection[str]],
    str,
] = Operation(DEFAULT_OPERATIONS["concat"])


class DiseasePhenotypePairs(DerivedRelation(pair_rows)):
    options = DerivedRelationOptions(
        name="disease_phenotype_pairs",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per (disease, phenotype) pair the resolved HPO "
                    "annotations state"
                ),
                identity=("pair",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's disease-phenotype association "
                    "index: every (disease, phenotype) pair the pinned HPO "
                    "annotation file's annotations resolve to — the disease "
                    "side named by the disease-namespace term whose "
                    "cross-reference the file's identifier matches, the "
                    "phenotype side in the release's underscore spelling — "
                    "with the number of annotation rows supporting each "
                    "pair.",
                    limitations=(
                        Limitation(
                            "The release describes this dataset as "
                            "integrated from EFO, MONDO and HPO, but every "
                            "published row names resource 'HPO': the MONDO "
                            "branch of the release's code is parsed and "
                            "computed but never merged — dead code. This "
                            "index declares what the annotation file "
                            "states: HPO annotations resolved onto the "
                            "disease namespace. MONDO contributes nothing "
                            "here, and the shortfall against the "
                            "description is stated, not reproduced."
                        ),
                        Limitation(
                            "The file states ORPHA disease accessions, but "
                            "the disease namespace's cross-references spell "
                            "Orphanet identifiers 'Orphanet:' — the join "
                            "matches neither spelling, so the file's ORPHA "
                            "annotations resolve to no disease and drop "
                            "out silently, exactly as they do in the "
                            "published dataset (whose evidence rows name "
                            "OMIM and DECIPHER identifiers only). The "
                            "mismatch is stated, not repaired."
                        ),
                        Limitation(
                            "The disease side resolves against the "
                            "cross-references the surviving disease-"
                            "namespace terms state. The release "
                            "additionally resolves against the obsolete "
                            "cross-references donated to merged terms; an "
                            "annotation whose identifier matches only a "
                            "donated obsolete cross-reference resolves to "
                            "no pair here."
                        ),
                        Limitation(
                            "One annotation can fan out to several "
                            "diseases when several surviving terms state "
                            "the same cross-reference, and each resolved "
                            "pair carries the file's own spelling: the "
                            "index states no obsolete-phenotype "
                            "replacement — the release replaces obsoleted "
                            "phenotype terms with their current id through "
                            "the disease index, scoped to the phenotype "
                            "therapeutic area; this index states the HPO "
                            "identifier the file spells."
                        ),
                        Limitation(
                            "The index states the association and the "
                            "supporting annotation count only. The release "
                            "additionally publishes each pair's full "
                            "evidence struct — aspect, evidence type, "
                            "frequency, onset, modifiers, references, sex "
                            "and curation provenance per annotation — and "
                            "types its references as PubMed identifiers "
                            "although the file's reference column also "
                            "holds OMIM, DECIPHER and ORPHA accessions; "
                            "this index states none of those fields."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one (disease, phenotype) pair; the "
                        "annotation count is the number of resolved "
                        "annotation rows the pair carries, and a pair the "
                        "file does not annotate is absent, not empty."
                    ),
                ),
            ),
        ),
    )

    pair = computed_field(
        pair_rows.shape.disease.apply(
            join_pair,
            value_expression("|"),
            pair_rows.shape.phenotype,
        ),
        definition=FieldDefinition(
            "The declared pair key: the disease CURIE and the phenotype "
            "CURIE joined by vertical bars.",
        ),
        meaning=Omitted,
    )
    disease = computed_field(
        pair_rows.shape.disease,
        definition=FieldDefinition(
            "The disease-namespace term the annotation's disease "
            "identifier resolves to.",
        ),
        meaning=Omitted,
    )
    phenotype = computed_field(
        pair_rows.shape.phenotype,
        definition=FieldDefinition(
            "The phenotype term, in the release's underscore spelling.",
        ),
        meaning=Omitted,
    )
    annotation_count = computed_field(
        pair_rows.shape.annotation_count,
        definition=FieldDefinition(
            "The number of resolved annotation rows supporting the pair.",
        ),
        meaning=Omitted,
    )