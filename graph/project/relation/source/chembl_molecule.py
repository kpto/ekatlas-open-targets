"""The ChEMBL molecule rows the pinned intermediate states.

The slice reads the accession and the cross-references only: the
intermediate's structure, synonym, hierarchy and alert fields are outside
this slice.
"""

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
    Struct,
    field,
)

from project.asset.chembl_molecule_intermediate import (
    ChemblMoleculeIntermediate,
)


class ChemblMoleculeCrossReference(Struct):
    source: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The vocabulary or registry the cross-reference entry "
                "names as its source."
            ),
            null_meaning=(
                "The intermediate states no source for the entry."
            ),
        ),
        meaning=Omitted,
    )
    ids: Field[Array[str]] = field(
        definition=FieldDefinition(
            value=(
                "The identifiers the cross-reference entry states in its "
                "source."
            ),
            null_meaning=(
                "The intermediate states no identifiers for the entry."
            ),
        ),
        meaning=Omitted,
    )


class ChemblMolecule(SourceRelation[ChemblMoleculeIntermediate]):
    options = SourceRelationOptions(
        name="chembl_molecule",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per ChEMBL molecule in the pinned "
                    "intermediate"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the drug slice its molecule rows: every ChEMBL "
                    "molecule the pinned intermediate states, with the "
                    "accession and the cross-references the intermediate "
                    "gives it.",
                    limitations=(
                        Limitation(
                            "A validated intermediate of the release "
                            "pipeline, not the ChEMBL release itself; the "
                            "tables the intermediate joined are not "
                            "re-decoded here."
                        ),
                        Limitation(
                            "A molecule the intermediate omits is outside "
                            "the drug slice whatever the ChEMBL release "
                            "states about it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The intermediate states one row per internal "
                        "ChEMBL molecule; the identifier is the CHEMBL "
                        "accession where the intermediate names one."
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        name="id",
        definition=FieldDefinition(
            value=(
                "The molecule's CHEMBL accession as the intermediate "
                "states it."
            ),
            null_meaning=(
                "The intermediate states no accession for this row."
            ),
        ),
        meaning=Omitted,
    )
    crossReferences: Field[Array[ChemblMoleculeCrossReference | None]] = field(
        name="crossReferences",
        definition=FieldDefinition(
            value=(
                "The cross-references the intermediate folded into the "
                "molecule, each naming its source and the identifiers it "
                "states in that source."
            ),
            null_meaning=(
                "The intermediate folded no cross-reference into this "
                "molecule."
            ),
        ),
        meaning=Omitted,
    )