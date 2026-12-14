"""The two routes by which a Gene2Phenotype entry's stated disease resolves.

The stated-identifier route queries the given OnToma identifier lookup with
the entry's stated MONDO or OMIM identifier, normalised the way the lookup's
keys are normalised; the lookup table's own label table is not queried, its
keys being normalised on a text track this slice does not re-run. The
label route strips the gene-specific qualifier the curator prefixed to the
disease name and matches the surviving namespace's labels exactly. Both
routes keep only the CURIEs the namespace survives with.
"""

from ekatlas import (
    DEFAULT_OPERATIONS,
    Definition,
    Nullable,
    Omitted,
    Selection,
    Shape,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.expressions import Operation

from project.expression.identifier_key import identifier_key
from project.expression.strip_gene_qualifier import strip_gene_qualifier
from project.relation.derived.coalesced_ontology_term.relation import (
    CoalescedOntologyTerm,
)
from project.relation.derived.gene2phenotype_evidence.relation import (
    Gene2PhenotypeEvidence,
)
from project.relation.source.ontoma_disease_id_lookup import (
    DiseaseIdResolution,
    OntomaDiseaseIdLookup,
)

append_stated_id: Operation[[Selection[str], Selection[str]], str] = (
    Operation(DEFAULT_OPERATIONS["append"])
)

evidence_rows = Gene2PhenotypeEvidence.row_source()


class StatedDiseaseIdEntry(Shape):
    entityKind: Selection[Nullable[str]]
    entityType: Selection[Nullable[str]]
    entityLabelNormalised: Selection[Nullable[str]]
    entityIds: Selection[DiseaseIdResolution]


id_lookup_rows = OntomaDiseaseIdLookup.row_source().where(
    lambda lookup: lookup.entityKind.alter_rows().drop_null().equals("id")
    .and_(
        lookup.entityType.alter_rows().drop_null().equals("DS"),
    ),
).unnest(
    lambda lookup: lookup.entityIds, out=StatedDiseaseIdEntry,
)

namespace_id_rows = id_lookup_rows.join(
    CoalescedOntologyTerm.row_source(),
    on=lambda lookup, term: (
        lookup.entityIds.extract(
            lambda resolution: resolution.entityId,
        ).alter_rows().drop_null(),
        term.term,
    ),
    how="inner",
)


class ResolvedDiseaseIds(Stage(namespace_id_rows)):
    options = StageOptions(
        name="resolved_disease_ids",
        definition=Definition(
            grain=(
                "one row per normalised source identifier and disease CURIE "
                "the identifier lookup resolves, among the namespace's "
                "surviving terms"
            ),
            identity=("disease_id_key", "disease_id"),
        ),
    )

    disease_id_key = computed_field(
        namespace_id_rows.shape.left.extract(
            lambda lookup: lookup.entityLabelNormalised,
        ).alter_rows().drop_null(),
        meaning=Omitted,
    )
    disease_id = computed_field(
        namespace_id_rows.shape.right.extract(
            lambda term: term.term,
        ),
        meaning=Omitted,
    )


stated_id_route = evidence_rows.join(
    ResolvedDiseaseIds.row_source(),
    on=lambda entry, resolved: (
        identifier_key(
            entry.disease_mondo.default_to(
                append_stated_id(
                    value_expression("OMIM:"),
                    entry.disease_mim.to_string(),
                ).alter_rows().drop_null(),
            ),
        ),
        resolved.disease_id_key,
    ),
    how="inner",
)

label_route = evidence_rows.join(
    CoalescedOntologyTerm.row_source(),
    on=lambda entry, term: (
        strip_gene_qualifier(entry.disease_name).alter_rows().drop_null(),
        term.label,
    ),
    how="inner",
)


class IdRouteRows(Stage(stated_id_route)):
    options = StageOptions(
        name="g2p_stated_id_route",
        definition=Definition(
            grain=(
                "one row per Gene2Phenotype entry and disease CURIE its "
                "stated disease identifier resolves to"
            ),
            identity=("g2p_id", "disease_id"),
        ),
    )

    g2p_id = computed_field(
        stated_id_route.shape.left.extract(
            lambda entry: entry.g2p_id,
        ).alter_rows().drop_null(),
        name="g2p_id",
        meaning=Omitted,
    )
    disease_id = computed_field(
        stated_id_route.shape.right.extract(
            lambda resolved: resolved.disease_id,
        ),
        meaning=Omitted,
    )


class LabelRouteRows(Stage(label_route)):
    options = StageOptions(
        name="g2p_label_route",
        definition=Definition(
            grain=(
                "one row per Gene2Phenotype entry and disease CURIE its "
                "stated disease name matches"
            ),
            identity=("g2p_id", "disease_id"),
        ),
    )

    g2p_id = computed_field(
        label_route.shape.left.extract(
            lambda entry: entry.g2p_id,
        ).alter_rows().drop_null(),
        name="g2p_id",
        meaning=Omitted,
    )
    disease_id = computed_field(
        label_route.shape.right.extract(
            lambda term: term.term,
        ),
        meaning=Omitted,
    )
