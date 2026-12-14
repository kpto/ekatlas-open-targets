"""The gene-to-term annotations the pinned GO annotation file states.

The file states no row identity, so this relation states no contract; the
gene-set relation that declares what it composes carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.go_annotations import GoAnnotations


class GoaHumanAnnotations(SourceRelation[GoAnnotations]):
    options = SourceRelationOptions(
        name="goa_human_annotations",
        contract=Omitted,
    )

    database: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The database the row states as the annotation's source; "
                "measured, every row states 'UniProtKB'."
            ),
            null_meaning="The file states no database for the row.",
        ),
        meaning=Omitted,
    )
    object_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The UniProtKB accession the annotation is about."
            ),
            null_meaning="The file states no object accession.",
        ),
        meaning=Omitted,
    )
    object_symbol: Field[str] = field(
        definition=FieldDefinition(
            value="The gene symbol the file states for the object.",
            null_meaning="The file states no symbol for the object.",
        ),
        meaning=Omitted,
    )
    stated_relation: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The relation the file states between the object and the "
                "GO term — measured: 'enables', 'located_in', "
                "'involved_in', 'is_active_in', 'part_of' and other GO "
                "relation terms — prefixed 'NOT|' on the 1,289 rows that "
                "state a negative annotation; the GAF format calls this "
                "column 'Qualifier'."
            ),
            null_meaning="The file states no relation for the row.",
        ),
        meaning=Omitted,
    )
    go_id: Field[str] = field(
        definition=FieldDefinition(
            value="The GO term accession the annotation is to.",
            null_meaning="The file states no GO term.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The reference the row states as the annotation's "
                "evidence — a PMID, a GO_REF or another identifier; "
                "measured, every row states one."
            ),
            null_meaning="The file states no reference.",
        ),
        meaning=Omitted,
    )
    evidence_code: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The evidence code the row assigns the annotation: IPI, "
                "IEA, TAS, IDA, IBA, ISS, IMP, NAS, EXP and the others the "
                "file states."
            ),
            null_meaning="The file states no evidence code.",
        ),
        meaning=Omitted,
    )
    with_from: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The supporting identifier the with/from column states; "
                "measured, 534,511 of the 828,740 rows state one."
            ),
            null_meaning="The file states no supporting identifier.",
        ),
        meaning=Omitted,
    )
    aspect: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The aspect letter the row states: 'F', 'P' or 'C'."
            ),
            null_meaning="The file states no aspect.",
        ),
        meaning=Omitted,
    )
    object_name: Field[str] = field(
        definition=FieldDefinition(
            value="The name the file states for the annotated object.",
            null_meaning="The file states no name for the object.",
        ),
        meaning=Omitted,
    )
    object_synonym: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The synonym the file states for the object; measured, "
                "271 rows state none."
            ),
            null_meaning="The file states no synonym for the object.",
        ),
        meaning=Omitted,
    )
    object_type: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The object type the file states; measured, every row "
                "states 'protein'."
            ),
            null_meaning="The file states no object type.",
        ),
        meaning=Omitted,
    )
    taxon: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The taxon the annotation is attributed to, as a "
                "'taxon:' identifier; measured, every row states "
                "taxon:9606 and some rows state further taxa beside it."
            ),
            null_meaning="The file states no taxon.",
        ),
        meaning=Omitted,
    )
    annotation_date: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The date the file states for the annotation, as YYYYMMDD "
                "text."
            ),
            null_meaning="The file states no date.",
        ),
        meaning=Omitted,
    )
    assigned_by: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The source the file states as assigning the annotation."
            ),
            null_meaning="The file states no assigning source.",
        ),
        meaning=Omitted,
    )
    annotation_extension: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The annotation extension the file states; measured, "
                "38,531 rows state one."
            ),
            null_meaning="The file states no annotation extension.",
        ),
        meaning=Omitted,
    )
    gene_product_form_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The gene product form identifier the file states; "
                "measured, the file states this column empty on every row."
            ),
            null_meaning=(
                "The file states no gene product form identifier."
            ),
        ),
        meaning=Omitted,
    )
