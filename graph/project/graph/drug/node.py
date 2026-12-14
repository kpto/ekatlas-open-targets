"""The platform's drug record: a drug index entry."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    Purpose,
)


class DrugNode(Node):

    options = NodeOptions(
        name="drug",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a ChEMBL molecule as the platform's drug index "
                "entry: the record a researcher follows from target or "
                "disease evidence to the drug or clinical-candidate "
                "molecule the evidence implicates.",
                limitations=(
                    Limitation(
                        "A drug record's existence asserts that the "
                        "molecule meets the slice's declared drug criteria; "
                        "it asserts nothing about approval, prescribing, "
                        "safety, efficacy or clinical stage."
                    ),
                    Limitation(
                        "The slice implements three of the four criteria "
                        "the consortium's code declares; a molecule named "
                        "only through the absent AACT-mechanism or "
                        "chemical-probe criterion has no record here."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A drug is one ChEMBL molecule, identified by its "
                    "CHEMBL accession."
                ),
            ),
        ),
    )