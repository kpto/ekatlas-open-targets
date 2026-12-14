"""The assay-endpoint rows the pinned ToxCast file states."""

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

from project.asset.target_safety_tabular import TargetSafetyTabular


class SafetyToxcastRows(SourceRelation[TargetSafetyTabular]):
    options = SourceRelationOptions(
        name="safety_toxcast_rows",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per assay endpoint the pinned ToxCast file "
                    "states for a gene symbol"
                ),
                identity=("official_symbol", "assay_component_endpoint_name"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the assay endpoint observations the pinned "
                    "ToxCast file gives: for every gene symbol the file "
                    "carries, the assay component endpoint it states the "
                    "observation against.",
                    limitations=(
                        Limitation(
                            "The gene is named by the file's official "
                            "symbol: no Ensembl resolution is performed "
                            "here, and the symbols that resolve to nothing "
                            "in the platform's resolution carry no gene "
                            "identity.",
                        ),
                        Limitation(
                            "The file's event-identifier column is empty on "
                            "every one of its 759 rows: it states no event "
                            "identity, and none is read here.",
                        ),
                        Limitation(
                            "24 rows state no official symbol; the file "
                            "gives no gene for them.",
                        ),
                        Limitation(
                            "The file's assay-component description, "
                            "biological-process target, tissue, cell format "
                            "and assay-format columns are not read here.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one assay endpoint for one gene symbol; "
                        "no two rows share the symbol and endpoint "
                        "composition."
                    ),
                ),
            ),
        ),
    )

    official_symbol: Field[str] = field(
        name="official_symbol",
        definition=FieldDefinition(
            value=(
                "The official gene symbol the file states for the assay "
                "endpoint observation."
            ),
            null_meaning=(
                "The file states no official gene symbol for this row."
            ),
        ),
        meaning=Omitted,
    )
    assay_component_endpoint_name: Field[str] = field(
        name="assay_component_endpoint_name",
        definition=FieldDefinition(
            value=(
                "The assay component endpoint the file states the "
                "observation against, in the file's own words."
            ),
            null_meaning=(
                "The file states no assay component endpoint for this row."
            ),
        ),
        meaning=Omitted,
    )
