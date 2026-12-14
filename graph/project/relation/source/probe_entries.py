"""The probe entries the pinned probe workbook states."""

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

from project.asset.chemical_probes import ChemicalProbes


class ProbeEntries(SourceRelation[ChemicalProbes]):
    options = SourceRelationOptions(
        name="probe_entries",
        contract=Contract(
            definition=Definition(
                grain="one row per probe the pinned sheet states",
                identity=("pdid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State every probe the pinned sheet states: the "
                    "probe's identifier, name, control, and the membership "
                    "columns the sheet states for it, as the sheet states "
                    "them.",
                    limitations=(
                        Limitation(
                            "The membership columns — high quality, "
                            "experimental probe, calculated probe — are "
                            "one-hot columns: the sheet states '1' for a "
                            "member row and states nothing otherwise; the "
                            "reading of the stated nothing as non-membership "
                            "is the sheet's own one-hot structure, and the "
                            "high-quality column is the workbook's curated "
                            "judgment with no stated criterion."
                        ),
                        Limitation(
                            "The sheet states sixteen further set columns "
                            "naming the probe collections the probe "
                            "belongs to; this relation reads the three "
                            "columns the probe index carries and the other "
                            "thirteen back no field here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one probe; no two rows share one probe "
                        "identifier, measured over the 1,511 rows the sheet "
                        "states."
                    ),
                    Claim(
                        "Measured membership: every row states the "
                        "experimental-probe column, 965 rows state the "
                        "high-quality column and 374 rows state the "
                        "calculated-probe column."
                    ),
                ),
            ),
        ),
    )

    probe_id: Field[str] = field(
        name="pdid",
        definition=FieldDefinition(
            value=(
                "The probe identifier the sheet states — the probe "
                "source's own identifier scheme."
            ),
            null_meaning="The sheet states no probe identifier.",
        ),
        meaning=Omitted,
    )
    compound_name: Field[str] = field(
        definition=FieldDefinition(
            value="The compound name the sheet states for the probe.",
            null_meaning="The sheet states no compound name.",
        ),
        meaning=Omitted,
    )
    control_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The name of the control compound the sheet states for the "
                "probe, where it states one."
            ),
            null_meaning="The sheet states no control.",
        ),
        meaning=Omitted,
    )
    high_quality: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The high-quality membership column — the sheet's "
                "'High-quality chemical probes' column: the sheet states "
                "'1' for the 965 member rows and states nothing for the "
                "other 546, measured."
            ),
            null_meaning="The sheet states no high-quality membership.",
        ),
        meaning=Omitted,
    )
    experimental: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The experimental-probe membership column — the sheet's "
                "'experimental probe' column: the sheet states '1' on "
                "every one of the 1,511 rows, measured."
            ),
            null_meaning="The sheet states no experimental membership.",
        ),
        meaning=Omitted,
    )
    calculated: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The calculated-probe membership column — the sheet's "
                "'calculated probe' column: the sheet states '1' for the "
                "374 member rows and states nothing for the other 1,137, "
                "measured."
            ),
            null_meaning="The sheet states no calculated membership.",
        ),
        meaning=Omitted,
    )
