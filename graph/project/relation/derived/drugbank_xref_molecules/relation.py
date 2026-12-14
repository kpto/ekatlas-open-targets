"""The molecules the pinned intermediate states with a DrugBank cross-reference."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Nullable,
    Omitted,
    Purpose,
    Selection,
    Shape,
    computed_field,
)

from project.relation.source.chembl_molecule import (
    ChemblMolecule,
    ChemblMoleculeCrossReference,
)


class CrossReferencedMolecule(Shape):
    id: Selection[Nullable[str]]
    crossReferences: Selection[Nullable[ChemblMoleculeCrossReference]]


class MoleculeKey(Shape):
    molecule_id: Selection[str]


cross_reference_rows = ChemblMolecule.row_source().unnest(
    lambda molecule: molecule.crossReferences,
    out=CrossReferencedMolecule,
)

drugbank_rows = (
    cross_reference_rows
    .where(
        lambda row: row.crossReferences
        .extract(lambda xref: xref.source)
        .alter_rows().drop_null()
        .equals("drugbank")
    )
    .group_by(keys=MoleculeKey, by=lambda row: {"molecule_id": row.id})
)


class DrugbankXrefMolecules(DerivedRelation(drugbank_rows)):
    options = DerivedRelationOptions(
        name="drugbank_xref_molecules",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per ChEMBL molecule the pinned intermediate "
                    "states with a DrugBank cross-reference"
                ),
                identity=("molecule_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the DrugBank-criterion molecules: every ChEMBL "
                    "molecule the pinned intermediate states with a "
                    "cross-reference to DrugBank, named by the accession "
                    "the intermediate gives it.",
                    limitations=(
                        Limitation(
                            "The cross-reference is as the release pipeline "
                            "folded it into the intermediate; this relation "
                            "does not re-derive it from the raw DrugBank "
                            "mapping."
                        ),
                        Limitation(
                            "A DrugBank cross-reference states that the "
                            "pipeline mapped the molecule to DrugBank; it "
                            "asserts nothing about the molecule's drug "
                            "status, approval or use."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule the pinned intermediate "
                        "states with at least one DrugBank "
                        "cross-reference; the accession names it."
                    ),
                ),
            ),
        ),
    )

    molecule_id = computed_field(
        drugbank_rows.shape.by.extract(lambda key: key.molecule_id),
        definition=FieldDefinition(
            "The molecule's CHEMBL accession as the intermediate states it.",
        ),
        meaning=Omitted,
    )