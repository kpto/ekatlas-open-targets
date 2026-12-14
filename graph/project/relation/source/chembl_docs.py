"""The document rows the pinned ChEMBL 37 archive states."""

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

from project.asset.chembl_postgresql_dump import ChemblPostgresqlDump


class ChemblDocs(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_docs",
        contract=Contract(
            definition=Definition(
                grain="one row per document ChEMBL 37 states",
                identity=("doc_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its documents: every "
                    "document the pinned ChEMBL 37 archive states, so the "
                    "publication a measurement is cited from can be named "
                    "by its ChEMBL identifier, type, PubMed identifier and "
                    "year.",
                    limitations=(
                        Limitation(
                            "The archive states the journal, volume, issue, "
                            "pages, DOI, title, authors and abstract of "
                            "each document that back no relation here; the "
                            "slice reads the identifiers, type and year."
                        ),
                        Limitation(
                            "A document ChEMBL cites a measurement to is "
                            "stated as ChEMBL states it; the slice "
                            "re-resolves no citation."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per document; the "
                        "identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    doc_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the document.",
        ),
        meaning=Omitted,
    )
    chembl_id: Field[str] = field(
        definition=FieldDefinition(
            "ChEMBL's document accession (e.g. 'CHEMBL1146658').",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[int] = field(
        definition=FieldDefinition(
            "The PubMed identifier of the document, where ChEMBL states "
            "one.",
            null_meaning="ChEMBL 37 states no PubMed identifier.",
        ),
        meaning=Omitted,
    )
    year: Field[int] = field(
        definition=FieldDefinition(
            "The year of the document as ChEMBL states it.",
            null_meaning="ChEMBL 37 states no year.",
        ),
        meaning=Omitted,
    )
    doc_type: Field[str] = field(
        definition=FieldDefinition(
            "The type of document ChEMBL assigns (e.g. 'PUBLICATION').",
        ),
        meaning=Omitted,
    )
