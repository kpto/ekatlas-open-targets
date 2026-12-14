"""The preferred names the pinned molecule intermediate states.

The drug-index slice reads the intermediate's accessions and
cross-references; this relation reads the preferred-name field for the drug
family's name-based drug resolution, and states nothing about the
intermediate's synonyms, trade names, structure, hierarchy or alert fields.
"""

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

from project.asset.chembl_molecule_intermediate import (
    ChemblMoleculeIntermediate,
)


class ChemblMoleculeNames(SourceRelation[ChemblMoleculeIntermediate]):
    options = SourceRelationOptions(
        name="chembl_molecule_names",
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
                    "Give the drug family's name resolution its name "
                    "rows: every ChEMBL molecule the pinned intermediate "
                    "states, with the accession and the preferred name the "
                    "intermediate gives it.",
                    limitations=(
                        Limitation(
                            "Only the preferred name is in scope: the "
                            "intermediate's synonyms, trade names, "
                            "structure, hierarchy and alert fields back no "
                            "relation here, and a molecule known by a "
                            "synonym the preferred name does not carry is "
                            "invisible to a name lookup."
                        ),
                        Limitation(
                            "A molecule the intermediate omits is outside "
                            "the name resolution whatever the ChEMBL "
                            "release states about it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one ChEMBL molecule; the accession "
                        "names it and the preferred name is the name the "
                        "intermediate states for it."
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
            null_meaning="The intermediate states no accession for this row.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        name="name",
        definition=FieldDefinition(
            value=(
                "The molecule's preferred name as the intermediate states "
                "it; the intermediate states the accession itself where it "
                "states no better name."
            ),
            null_meaning="The intermediate states no preferred name.",
        ),
        meaning=Omitted,
    )
