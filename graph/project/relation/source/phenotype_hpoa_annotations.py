"""The disease-to-phenotype annotations the pinned HPO annotation file states."""

from ekatlas import (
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

from project.asset.phenotype_hpoa import PhenotypeHpoa


class PhenotypeHpoaAnnotations(SourceRelation[PhenotypeHpoa]):
    options = SourceRelationOptions(
        name="phenotype_hpoa_annotations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per annotation the pinned HPO annotation file "
                    "states"
                ),
                identity=("database_id", "hpo_id", "reference", "evidence"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the disease-to-phenotype annotations HPO's "
                    "curators state, exactly as the file states them: the "
                    "raw material of the platform's disease-phenotype "
                    "association index.",
                    limitations=(
                        Limitation(
                            "The file states annotations, not their "
                            "interpretation: the same disease and phenotype "
                            "can be annotated by several rows, and a row's "
                            "absence is silence, not a declared negative."
                        ),
                        Limitation(
                            "The disease identifiers are source accessions "
                            "(OMIM, ORPHA, DECIPHER); the file states no "
                            "mapping onto any disease namespace."
                        ),
                        Limitation(
                            "An empty cell is the file's blank; the decoder "
                            "keeps it as the empty string the file states, "
                            "and the qualifier, frequency, onset, modifier, "
                            "sex and reference columns are nullable where "
                            "the file leaves them blank."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The file states one row per curated annotation; "
                        "the disease identifier, HPO term, reference and "
                        "evidence code are stated wherever the file states "
                        "the annotation."
                    ),
                ),
            ),
        ),
    )

    database_id: Field[str] = field(
        definition=FieldDefinition(
            "The disease identifier the file states (OMIM, ORPHA or "
            "DECIPHER accession).",
        ),
        meaning=Omitted,
    )
    disease_name: Field[str] = field(
        definition=FieldDefinition(
            "The disease name the file states alongside the identifier.",
        ),
        meaning=Omitted,
    )
    qualifier: Field[str] = field(
        definition=FieldDefinition(
            "The annotation qualifier the file states, when it states one.",
        ),
        meaning=Omitted,
    )
    hpo_id: Field[str] = field(
        definition=FieldDefinition(
            "The HPO phenotype term the file states, in colon form.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=FieldDefinition(
            "The references the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    evidence: Field[str] = field(
        definition=FieldDefinition(
            "The evidence code the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    onset: Field[str] = field(
        definition=FieldDefinition(
            "The onset qualifiers the file states, when it states them.",
        ),
        meaning=Omitted,
    )
    frequency: Field[str] = field(
        definition=FieldDefinition(
            "The frequency the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    sex: Field[str] = field(
        definition=FieldDefinition(
            "The sex qualifier the file states, when it states one.",
        ),
        meaning=Omitted,
    )
    modifier: Field[str] = field(
        definition=FieldDefinition(
            "The modifiers the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    aspect: Field[str] = field(
        definition=FieldDefinition(
            "The aspect the file states for the annotation.",
        ),
        meaning=Omitted,
    )
    biocuration: Field[str] = field(
        definition=FieldDefinition(
            "The curation provenance the file states for the annotation.",
        ),
        meaning=Omitted,
    )