"""The linked compounds the pinned probe-links file states."""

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

from project.asset.probe_compound_links import ProbeCompoundLinks


class ProbeCompoundLinks(SourceRelation[ProbeCompoundLinks]):
    options = SourceRelationOptions(
        name="probe_compound_links",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per linked compound the pinned file states"
                ),
                identity=("pdid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State every linked compound the pinned file links: "
                    "the compound's probe identifier and the ChEMBL "
                    "accession the file's ChEMBL column states for it, as "
                    "the file states them.",
                    limitations=(
                        Limitation(
                            "The file links the probe source's whole "
                            "compound universe — 145,836 compounds, "
                            "measured — of which the workbook's 1,511 "
                            "probes are a subset; the file states "
                            "compounds no probe row states, and a compound "
                            "the file does not state carries no accession "
                            "here."
                        ),
                        Limitation(
                            "The ChEMBL column states at most one accession "
                            "per compound, measured; the file's other "
                            "forty-odd cross-reference columns back no "
                            "field here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one linked compound; no two rows share "
                        "one probe identifier, measured over the 145,836 "
                        "rows the file states."
                    ),
                ),
            ),
        ),
    )

    probe_id: Field[str] = field(
        name="pdid",
        definition=FieldDefinition(
            value=(
                "The probe identifier the file states for the compound — "
                "the same identifier scheme the workbook's probe sheets "
                "state."
            ),
            null_meaning="The file states no probe identifier.",
        ),
        meaning=Omitted,
    )
    chembl_id: Field[str] = field(
        name="ChEMBL",
        definition=FieldDefinition(
            value=(
                "The ChEMBL accession the file's ChEMBL column states for "
                "the compound, where it states one."
            ),
            null_meaning="The file states no ChEMBL accession.",
        ),
        meaning=Omitted,
    )
