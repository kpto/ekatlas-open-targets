"""The platform's ChEMBL bioactivity record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class ChemblBioactivityNode(Node):

    options = NodeOptions(
        name="chembl_bioactivity",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one bioactivity measurement and its credited "
                "target as the platform's measurement record: the record "
                "a researcher reaches when asking what ChEMBL measured "
                "against a target — the potency, the assay, the document "
                "and the drug the measurement implicates.",
                limitations=(
                    Limitation(
                        "A record asserts that ChEMBL 37 states the "
                        "measurement and that the release's funnel keeps "
                        "it; it asserts no therapeutic claim, and the "
                        "pChEMBL value is ChEMBL's own convention for "
                        "comparing across measurement types.",
                    ),
                    Limitation(
                        "The credited target follows the release's credit "
                        "rule over the graph's own accession resolution; "
                        "a measurement on a target the resolution does "
                        "not map has no record here.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A bioactivity record is one measurement and credited "
                    "target of the pinned ChEMBL 37 dump, keyed by the "
                    "declared composition of the ChEMBL activity "
                    "identifier and the credited gene.",
                ),
            ),
        ),
    )

    target_id: PropertySlot[str] = property(
        meaning=Meaning(
            claims=(
                Claim("The Ensembl gene the measurement is credited to."),
            ),
        ),
    )
    drug_from_source_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The CHEMBL accession of the tested molecule."),
            ),
        ),
    )
    drug_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The CHEMBL accession of the platform's drug record "
                    "for the tested molecule, where it is a drug.",
                ),
            ),
        ),
    )
    pchembl_value: PropertySlot[float] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "ChEMBL's pChEMBL value for the measurement.",
                ),
            ),
        ),
    )
    standard_measurement_type: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The standardised measurement type."),
            ),
        ),
    )
    standard_measurement_value: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The standardised measurement value."),
            ),
        ),
    )
    measurement_class: PropertySlot[str] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "What the measurement quantifies: affinity, "
                    "inhibition or functional potency.",
                ),
            ),
        ),
    )
    activity_outcome: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The depositor's verdict where one is recorded.",
                ),
            ),
        ),
    )
    assay_action_type: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The action type ChEMBL records on the activity."),
            ),
        ),
    )
    le: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim("ChEMBL's ligand efficiency for the activity."),
            ),
        ),
    )
    lle: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "ChEMBL's lipophilic ligand efficiency for the "
                    "activity.",
                ),
            ),
        ),
    )
    assay_id: PropertySlot[str] = property(
        meaning=Meaning(
            claims=(
                Claim("The ChEMBL assay accession the measurement "
                      "belongs to."),
            ),
        ),
    )
    assay_type: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The assay type ChEMBL assigns."),
            ),
        ),
    )
    assay_description: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The description of the assay."),
            ),
        ),
    )
    assay_organism: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The organism the assay was run in; homologue assays "
                    "are kept and flagged by the confidence score.",
                ),
            ),
        ),
    )
    confidence_score: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "ChEMBL's curation confidence score for the assay.",
                ),
            ),
        ),
    )
    variant_from_source: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The mutation description the assay targets, where "
                    "the dump names one.",
                ),
            ),
        ),
    )
    target_from_source_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The CHEMBL accession of the target the assay "
                    "measures against.",
                ),
            ),
        ),
    )
    complex_flag: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the measurement's target credits more than "
                    "one gene.",
                ),
            ),
        ),
    )
    document_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The ChEMBL document accession the measurement is "
                    "cited from.",
                ),
            ),
        ),
    )
    doc_type: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The type of the cited document."),
            ),
        ),
    )
    pubmed_id: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The PubMed identifier of the cited document."),
            ),
        ),
    )
    year: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The year of the cited document."),
            ),
        ),
    )
