"""The drug warnings ChEMBL 37 curates, deduplicated as the release deduplicates them."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.drug_warning._stage import (
    drug_warning_rows,
)


class DrugWarning(DerivedRelation(drug_warning_rows)):
    options = DerivedRelationOptions(
        name="drug_warning",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per curated drug warning ChEMBL 37 states for "
                    "a drug molecule, after the release's deduplication of "
                    "warnings that resolve to the same drug"
                ),
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's drug warnings: every black-box "
                    "or withdrawal warning ChEMBL 37 curates for a drug "
                    "molecule, with the toxicity class, issuing country, "
                    "description, year, EFO mapping and supporting "
                    "references ChEMBL gives it, and the accessions of the "
                    "molecules the warning names.",
                    limitations=(
                        Limitation(
                            "The deduplication is the release's publication "
                            "policy, re-derived as a declared step: warnings "
                            "identical on every display field and on their "
                            "references are merged into the lowest ChEMBL "
                            "warning identifier and carry the union of the "
                            "merged warnings' accessions. The pinned dump "
                            "states 2,304 warnings; the merge yields the "
                            "2,009 warnings the release publishes.",
                        ),
                        Limitation(
                            "The warning type is carried as ChEMBL states "
                            "it; the release closes the vocabulary to its "
                            "ChEMBL 37 warning-type terms, and this "
                            "relation does not.",
                        ),
                        Limitation(
                            "The release requires a warning type and an "
                            "issuing country; the pinned dump states both "
                            "for every warning it states (measured), and "
                            "the requirement is not re-asserted here.",
                        ),
                        Limitation(
                            "The EFO identifiers are carried as ChEMBL "
                            "states them; resolution to the platform's "
                            "disease namespace is not performed here.",
                        ),
                        Limitation(
                            "The references are three positionally "
                            "corresponding arrays — identifier, source and "
                            "URL — in ChEMBL's reference-identifier order; "
                            "the release carries them as one array of "
                            "reference records.",
                        ),
                        Limitation(
                            "A warning is ChEMBL's curation of a "
                            "regulatory action following its own "
                            "methodology; this relation re-derives no "
                            "regulatory decision and states no warning the "
                            "dump does not state.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one deduplicated warning; no two rows "
                        "share the warning identifier.",
                    ),
                    Claim(
                        "Every row's accessions carry the molecule the "
                        "warning is stated for and, where the hierarchy "
                        "states one, its parent.",
                    ),
                ),
            ),
        ),
    )

    id = computed_field(
        drug_warning_rows.shape.id,
        definition=FieldDefinition(
            "The lowest ChEMBL warning identifier of the warning: the "
            "identifier of the warning the release states, or of the "
            "lowest-identified warning merged into it.",
        ),
        meaning=Omitted,
    )
    chembl_ids = computed_field(
        drug_warning_rows.shape.chembl_ids,
        definition=FieldDefinition(
            "The CHEMBL accessions the warning names — the molecule it is "
            "stated for and, where the hierarchy states one, its parent — "
            "deduplicated and stated in ascending order.",
        ),
        meaning=Omitted,
    )
    toxicity_class = computed_field(
        drug_warning_rows.shape.toxicity_class,
        definition=FieldDefinition(
            "The toxicity class ChEMBL assigns the warning (e.g. "
            "'hepatotoxicity').",
            null_meaning="ChEMBL 37 states no toxicity class.",
        ),
        meaning=Omitted,
    )
    country = computed_field(
        drug_warning_rows.shape.country,
        definition=FieldDefinition(
            "The country that issued the warning, as ChEMBL states it.",
            null_meaning="ChEMBL 37 states no issuing country.",
        ),
        meaning=Omitted,
    )
    description = computed_field(
        drug_warning_rows.shape.description,
        definition=FieldDefinition(
            "ChEMBL's description of the warning.",
            null_meaning="ChEMBL 37 states no warning description.",
        ),
        meaning=Omitted,
    )
    reference_ids = computed_field(
        drug_warning_rows.shape.reference_ids,
        definition=FieldDefinition(
            "The identifiers the references state in their sources, in "
            "ChEMBL's reference-identifier order, positionally "
            "corresponding to the reference sources and URLs.",
        ),
        meaning=Omitted,
    )
    reference_sources = computed_field(
        drug_warning_rows.shape.reference_sources,
        definition=FieldDefinition(
            "The bodies reporting the references (e.g. 'DailyMed', 'FDA'), "
            "in ChEMBL's reference-identifier order, positionally "
            "corresponding to the reference identifiers and URLs.",
        ),
        meaning=Omitted,
    )
    reference_urls = computed_field(
        drug_warning_rows.shape.reference_urls,
        definition=FieldDefinition(
            "The web addresses of the references, in ChEMBL's "
            "reference-identifier order, positionally corresponding to "
            "the reference identifiers and sources.",
        ),
        meaning=Omitted,
    )
    warning_type = computed_field(
        drug_warning_rows.shape.warning_type,
        definition=FieldDefinition(
            "The type of warning ChEMBL states (e.g. 'Black Box Warning', "
            "'Withdrawn').",
            null_meaning="ChEMBL 37 states no warning type.",
        ),
        meaning=Omitted,
    )
    year = computed_field(
        drug_warning_rows.shape.year,
        definition=FieldDefinition(
            "The year the warning was issued.",
            null_meaning="ChEMBL 37 states no warning year.",
        ),
        meaning=Omitted,
    )
    efo_term = computed_field(
        drug_warning_rows.shape.efo_term,
        definition=FieldDefinition(
            "The EFO term label ChEMBL maps the warning to.",
            null_meaning="ChEMBL 37 maps the warning to no EFO term.",
        ),
        meaning=Omitted,
    )
    efo_id = computed_field(
        drug_warning_rows.shape.efo_id,
        definition=FieldDefinition(
            "The EFO identifier ChEMBL maps the warning to.",
            null_meaning="ChEMBL 37 maps the warning to no EFO identifier.",
        ),
        meaning=Omitted,
    )
    efo_id_for_warning_class = computed_field(
        drug_warning_rows.shape.efo_id_for_warning_class,
        definition=FieldDefinition(
            "The EFO identifier ChEMBL maps the warning's class to.",
            null_meaning=(
                "ChEMBL 37 maps the warning class to no EFO identifier."
            ),
        ),
        meaning=Omitted,
    )
