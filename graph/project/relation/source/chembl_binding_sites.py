"""The binding-site rows the pinned ChEMBL 37 archive states."""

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

from project.asset.chembl_postgresql_dump import ChemblPostgresqlDump


class ChemblBindingSites(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_binding_sites",
        contract=Contract(
            definition=Definition(
                grain="one row per binding site ChEMBL 37 states",
                identity=("site_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its binding sites: every "
                    "binding site the pinned ChEMBL 37 archive states, so a "
                    "target's recorded binding site can scope which of its "
                    "components a measurement credits.",
                    limitations=(
                        Limitation(
                            "The archive states a site name per site that "
                            "backs no relation here; the slice reads the "
                            "site and the target it belongs to."
                        ),
                        Limitation(
                            "A recorded binding site is ChEMBL's curation "
                            "of where a target binds; it asserts no "
                            "mechanism, and a target with no recorded site "
                            "credits all of its mapped components under "
                            "the measurement slice's declared rule."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per binding site; the "
                        "identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    site_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the binding site.",
        ),
        meaning=Omitted,
    )
    tid: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the target the binding site "
            "belongs to.",
            null_meaning="ChEMBL 37 states no target for the binding site.",
        ),
        meaning=Omitted,
    )
