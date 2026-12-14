"""The chemical-probe index the pinned workbook's annotations and the platform's resolutions jointly state."""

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

from project.relation.derived.chemical_probe_index._stage import (
    index_rows,
)


class ChemicalProbeIndex(DerivedRelation(index_rows)):
    options = DerivedRelationOptions(
        name="chemical_probe_index",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per probe-target pair the pinned workbook's "
                    "human annotations resolve to a gene of the platform's "
                    "gene universe"
                ),
                identity=("probe_id", "target_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the platform's chemical-probe index: every "
                    "probe-target pair the pinned probe workbook's human "
                    "annotations resolve to a gene of the platform's "
                    "universe, with the probe's stated name, control, "
                    "action text, scores and membership columns, and the "
                    "ChEMBL accession the pinned links file states for the "
                    "probe where the pinned molecule intermediate carries "
                    "it.",
                    limitations=(
                        Limitation(
                            "The release resolves each annotation's gene "
                            "name through UniProt and its target universe; "
                            "the mirror resolves the stated gene name "
                            "through the pinned gene catalogue within the "
                            "gene universe — 70 of the workbook's 1,314 "
                            "human rows name a gene the resolution does "
                            "not resolve and drop — a different path, and "
                            "the two row sets are not reconciled."
                        ),
                        Limitation(
                            "The release publishes 1,265 rows over 1,248 "
                            "probes: 17 probes carry more than one "
                            "published row, a fan-out of the release's "
                            "UniProt resolution the mirror's one-to-one "
                            "catalogue resolution cannot re-derive; the "
                            "mirror states 1,244 pairs over 1,244 probes."
                        ),
                        Limitation(
                            "Of the 1,244 stated pairs, 1,181 probes have "
                            "a ChEMBL accession in the pinned links file "
                            "and 1,178 validate against the pinned "
                            "molecule intermediate; the remaining pairs "
                            "carry no accession, as the release publishes "
                            "its unmapped probes with a null accession "
                            "rather than dropping them."
                        ),
                        Limitation(
                            "The release's dataset carries a URL column "
                            "read from the workbook's compound-set tables "
                            "through one-hot membership columns whose "
                            "names must match the workbook exactly; this "
                            "index reads neither the compound-set tables "
                            "nor the sixteen further membership columns, "
                            "and states no URL."
                        ),
                        Limitation(
                            "The action text is stated as the workbook "
                            "states it — one text per row, semicolon-"
                            "joined where the workbook states more than "
                            "one member on 90 rows; the release splits it "
                            "into members and the mirror re-derives no "
                            "split."
                        ),
                        Limitation(
                            "The membership readings take the workbook's "
                            "one-hot structure as stated: '1' is "
                            "membership and the stated nothing is "
                            "non-membership; the high-quality column is "
                            "the workbook's curated judgment with no "
                            "stated criterion, and the three scores are "
                            "the probe sources' floats of unknown "
                            "provenance, carried ungraded."
                        ),
                        Limitation(
                            "The identity is the probe's own pdid and the "
                            "resolved Ensembl gene accession — the same "
                            "two identities the release's key composes; "
                            "no hash of them is reproduced here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one probe-target pair; no two rows "
                        "share the probe and gene accessions, and every "
                        "stated gene is a gene of the platform's "
                        "canonical-chromosome universe."
                    ),
                    Claim(
                        "Every row's probe is stated by the workbook's "
                        "probe sheet and its organism is the one the sheet "
                        "states for the annotation."
                    ),
                ),
            ),
        ),
    )

    probe_id = computed_field(
        index_rows.shape.left.extract(lambda entry: entry.probe_id),
        definition=FieldDefinition(
            "The probe identifier the workbook states for the pair.",
        ),
        meaning=Omitted,
    )
    target_id = computed_field(
        index_rows.shape.left.extract(lambda entry: entry.target_id),
        definition=FieldDefinition(
            "The Ensembl gene accession the workbook's gene name "
            "resolves to within the platform's gene universe.",
        ),
        meaning=Omitted,
    )
    target_from_source = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.target_from_source,
        ),
        definition=FieldDefinition(
            "The target as the probe source reports it, with the "
            "identifier schemes mixed and no type marker.",
        ),
        meaning=Omitted,
    )
    compound_name = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.compound_name,
        ),
        definition=FieldDefinition(
            "The compound name the workbook's probe sheet states for the "
            "probe.",
        ),
        meaning=Omitted,
    )
    control_name = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.control_name,
        ),
        definition=FieldDefinition(
            "The control compound name the workbook states for the probe, "
            "where it states one.",
        ),
        meaning=Omitted,
    )
    mechanism_of_action = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.mechanism_of_action,
        ),
        definition=FieldDefinition(
            "The action text the workbook states for the annotation, "
            "semicolon-joined where it states more than one member.",
        ),
        meaning=Omitted,
    )
    probe_likeness_score = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.probe_likeness_score,
        ),
        definition=FieldDefinition(
            "The probe-likeness score the workbook states, of the probe "
            "sources' provenance.",
        ),
        meaning=Omitted,
    )
    cells_score = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.cells_score,
        ),
        definition=FieldDefinition(
            "The cells score the workbook states, of Chemical "
            "Probes.org's provenance.",
        ),
        meaning=Omitted,
    )
    organisms_score = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.organisms_score,
        ),
        definition=FieldDefinition(
            "The organisms score the workbook states, of Chemical "
            "Probes.org's provenance.",
        ),
        meaning=Omitted,
    )
    is_high_quality = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.high_quality,
        ).default_to("0").equals("1"),
        definition=FieldDefinition(
            "Whether the workbook states the probe as a member of its "
            "high-quality chemical-probe column.",
        ),
        meaning=Omitted,
    )
    is_experimental = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.experimental,
        ).default_to("0").equals("1"),
        definition=FieldDefinition(
            "Whether the workbook states the probe as an experimental "
            "probe.",
        ),
        meaning=Omitted,
    )
    is_calculated = computed_field(
        index_rows.shape.left.extract(
            lambda entry: entry.calculated,
        ).default_to("0").equals("1"),
        definition=FieldDefinition(
            "Whether the workbook states the probe as a calculated probe.",
        ),
        meaning=Omitted,
    )
    drug_id = computed_field(
        index_rows.shape.right.extract(lambda linked: linked.drug_id),
        definition=FieldDefinition(
            "The ChEMBL accession the pinned links file states for the "
            "probe and the pinned molecule intermediate carries; absent "
            "where the file states none or the intermediate carries none.",
        ),
        meaning=Omitted,
    )
