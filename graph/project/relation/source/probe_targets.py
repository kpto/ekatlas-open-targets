"""The probe-target annotations the pinned probe workbook states.

The sheet states its rows by the probe and the annotated gene rather than by
a row identifier of its own; the relation states the composition the sheet's
own columns make unique, measured.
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

from project.asset.chemical_probes import ChemicalProbes


class ProbeTargets(SourceRelation[ChemicalProbes]):
    options = SourceRelationOptions(
        name="probe_targets",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per probe-target annotation the pinned sheet "
                    "states"
                ),
                identity=("pdid", "gene_name"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State every probe-target annotation the pinned sheet "
                    "makes: the probe, the compound name and structure, "
                    "the action text, the target as the probe source "
                    "reports it, the gene name, the organism, the control "
                    "and the probe scores, as the sheet states them.",
                    limitations=(
                        Limitation(
                            "The target column mixes identifier schemes — "
                            "gene symbols, protein names and accessions — "
                            "'as reported by the probe source', with no "
                            "type marker; scoping to a scheme is a derived "
                            "decision, not the sheet's."
                        ),
                        Limitation(
                            "The organism column states 'Homo sapiens' on "
                            "1,314 of the 1,511 rows and states nothing on "
                            "the other 197; the sheet states no other "
                            "organism, measured."
                        ),
                        Limitation(
                            "The three score columns state floats of "
                            "unknown provenance — computed by the probe "
                            "sources, not by the platform — and the sheet "
                            "states nothing about how they were produced."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one probe-target annotation; no two "
                        "rows share the probe and gene-name composition, "
                        "measured over the 1,511 rows the sheet states."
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
                "source's own identifier scheme, as the probe entry sheet "
                "states the same probes."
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
    action: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The action text the sheet states for the annotation — "
                "mechanism terms such as 'inhibitor', joined by semicolons "
                "where the sheet states more than one."
            ),
            null_meaning="The sheet states no action text.",
        ),
        meaning=Omitted,
    )
    target_from_source: Field[str] = field(
        name="target",
        definition=FieldDefinition(
            value=(
                "The target as the probe source reports it — gene symbols, "
                "protein names and accessions mixed, with no type marker."
            ),
            null_meaning="The probe source reports no target.",
        ),
        meaning=Omitted,
    )
    gene_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The gene name the sheet states for the annotated target."
            ),
            null_meaning="The sheet states no gene name.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The organism the sheet states for the annotation; measured, "
                "'Homo sapiens' on 1,314 rows and nothing on 197."
            ),
            null_meaning="The sheet states no organism.",
        ),
        meaning=Omitted,
    )
    control_name: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The name of the control compound the sheet states for the "
                "annotation, where it states one."
            ),
            null_meaning="The sheet states no control.",
        ),
        meaning=Omitted,
    )
    probe_likeness_score: Field[float] = field(
        definition=FieldDefinition(
            value=(
                "The probe-likeness score the sheet states — the "
                "'P&D probe-likeness score' column — as a float; the "
                "score's provenance is the probe source's, not the "
                "platform's."
            ),
            null_meaning="The sheet states no probe-likeness score.",
        ),
        meaning=Omitted,
    )
    cells_score: Field[float] = field(
        definition=FieldDefinition(
            value=(
                "The cells score the sheet states — the 'Cells score "
                "(Chemical Probes.org)' column — as a float; its "
                "provenance is the column's source, not the platform's."
            ),
            null_meaning="The sheet states no cells score.",
        ),
        meaning=Omitted,
    )
    organisms_score: Field[float] = field(
        definition=FieldDefinition(
            value=(
                "The organisms score the sheet states — the 'Organisms "
                "score (Chemical Probes.org)' column — as a float; its "
                "provenance is the column's source, not the platform's."
            ),
            null_meaning="The sheet states no organisms score.",
        ),
        meaning=Omitted,
    )
