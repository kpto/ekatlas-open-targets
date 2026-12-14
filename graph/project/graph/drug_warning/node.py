"""The platform's drug-warning record."""

from ekatlas import (
    Array,
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class DrugWarningNode(Node):

    options = NodeOptions(
        name="drug_warning",
        meaning=Meaning(
            purpose=Purpose(
                "Carry a curated drug warning as the platform's "
                "warning record: the record a researcher reaches when "
                "asking what black-box or withdrawal warnings ChEMBL "
                "states for a drug — its toxicity class, issuing country, "
                "description, year, EFO mapping, references and the "
                "molecules it names.",
                limitations=(
                    Limitation(
                        "A warning record asserts that ChEMBL 37 curates "
                        "the warning; it asserts no regulatory action of "
                        "this release, and the absence of a record is not "
                        "the absence of a warning.",
                    ),
                    Limitation(
                        "The molecules a warning names are carried as "
                        "accessions; a molecule the drug slice does not "
                        "state has no drug record to follow here.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A drug warning record is one deduplicated warning "
                    "ChEMBL 37 states, keyed by its ChEMBL warning "
                    "identifier.",
                ),
            ),
        ),
    )

    chembl_ids: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The CHEMBL accessions the warning names — the "
                    "molecule it is stated for and, where the hierarchy "
                    "states one, its parent.",
                ),
            ),
        ),
    )
    toxicity_class: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The toxicity class ChEMBL assigns the warning."),
            ),
        ),
    )
    country: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The country that issued the warning."),
            ),
        ),
    )
    description: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("ChEMBL's description of the warning."),
            ),
        ),
    )
    reference_ids: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The identifiers the references state in their "
                    "sources, positionally corresponding to the reference "
                    "sources and URLs.",
                ),
            ),
        ),
    )
    reference_sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The bodies reporting the references, positionally "
                    "corresponding to the reference identifiers and URLs.",
                ),
            ),
        ),
    )
    reference_urls: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The web addresses of the references, positionally "
                    "corresponding to the reference identifiers and "
                    "sources.",
                ),
            ),
        ),
    )
    warning_type: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The type of warning ChEMBL states (black box or "
                    "withdrawal).",
                ),
            ),
        ),
    )
    year: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The year the warning was issued."),
            ),
        ),
    )
    efo_term: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The EFO term label ChEMBL maps the warning to."),
            ),
        ),
    )
    efo_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The EFO identifier ChEMBL maps the warning to; the "
                    "platform's disease namespace resolves no further "
                    "here.",
                ),
            ),
        ),
    )
    efo_id_for_warning_class: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The EFO identifier ChEMBL maps the warning's class "
                    "to.",
                ),
            ),
        ),
    )
