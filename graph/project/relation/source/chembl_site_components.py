"""The site-component links the pinned ChEMBL 37 archive states."""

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


class ChemblSiteComponents(SourceRelation[ChemblPostgresqlDump]):
    options = SourceRelationOptions(
        name="chembl_site_components",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per link ChEMBL 37 states between a binding "
                    "site and one of its components"
                ),
                identity=("sitecomp_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Give the measurement slice its site-component links: "
                    "every link the pinned ChEMBL 37 archive states between "
                    "a binding site and one of its components, so the "
                    "components a recorded site holds can be identified.",
                    limitations=(
                        Limitation(
                            "The archive states a domain and residue-range "
                            "column per link that back no relation here; "
                            "the slice reads the site and component the "
                            "link joins."
                        ),
                        Limitation(
                            "A link asserts that ChEMBL places the "
                            "component in the site; it asserts no residue-"
                            "level binding geometry."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "The archive states one row per site-component "
                        "link; the identifier is ChEMBL's own."
                    ),
                ),
            ),
        ),
    )

    sitecomp_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the site-component link.",
        ),
        meaning=Omitted,
    )
    site_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's identifier of the binding site.",
        ),
        meaning=Omitted,
    )
    component_id: Field[int] = field(
        definition=FieldDefinition(
            "ChEMBL's internal identifier of the component in the site.",
        ),
        meaning=Omitted,
    )
