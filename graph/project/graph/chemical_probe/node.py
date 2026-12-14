"""The platform's chemical-probe record."""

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


class ChemicalProbeNode(Node):

    options = NodeOptions(
        name="chemical_probe",
        meaning=Meaning(
            purpose=Purpose(
                "Carry one probe-target pair as the platform's "
                "chemical-probe record: the record a researcher reaches "
                "when asking which target a chemical probe is stated "
                "against and what the pinned workbook states about the "
                "probe — its name, control, action text, scores and "
                "membership columns.",
                limitations=(
                    Limitation(
                        "A record asserts only that the pinned workbook "
                        "states the annotation and the platform's "
                        "resolution names the target; it asserts no "
                        "druggability, no tool quality beyond the "
                        "workbook's own curated columns, and no "
                        "therapeutic claim.",
                    ),
                    Limitation(
                        "The release's probe dataset additionally carries "
                        "the probe collections' URLs; the absence of those "
                        "here is a stated shortfall, not a statement about "
                        "the probe.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A chemical-probe record is one probe-target pair the "
                    "pinned workbook's human annotations resolve within the "
                    "platform's gene universe, with the probe's stated "
                    "characteristics.",
                ),
            ),
        ),
    )

    target_from_source: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The target as the probe source reports it, with "
                    "identifier schemes mixed and no type marker.",
                ),
            ),
        ),
    )
    compound_name: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The compound name the workbook states for the "
                    "probe.",
                ),
            ),
        ),
    )
    drug_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The ChEMBL accession the pinned links file states "
                    "for the probe and the pinned molecule intermediate "
                    "carries, where both state one.",
                ),
            ),
        ),
    )
    mechanism_of_action: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The action text the workbook states for the "
                    "annotation, as one semicolon-joined text.",
                ),
            ),
        ),
    )
    control_name: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The control compound name the workbook states for "
                    "the probe, where it states one.",
                ),
            ),
        ),
    )
    is_high_quality: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the workbook states the probe as a member "
                    "of its high-quality chemical-probe column — the "
                    "workbook's curated judgment, not a platform "
                    "assessment.",
                ),
            ),
        ),
    )
    is_experimental: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the workbook states the probe as an "
                    "experimental probe.",
                ),
            ),
        ),
    )
    is_calculated: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the workbook states the probe as a "
                    "calculated probe.",
                ),
            ),
        ),
    )
    probe_likeness_score: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The probe-likeness score the workbook states, of "
                    "the probe sources' provenance.",
                ),
            ),
        ),
    )
    cells_score: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The cells score the workbook states, of Chemical "
                    "Probes.org's provenance.",
                ),
            ),
        ),
    )
    organisms_score: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The organisms score the workbook states, of "
                    "Chemical Probes.org's provenance.",
                ),
            ),
        ),
    )
