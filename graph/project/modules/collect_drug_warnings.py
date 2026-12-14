"""Collect the warnings, molecule accessions and references of the warning slice.

Three operations compose the release's warning dataset as declared steps:

* ``collect_warning_ids`` reads the warning rows joined to their molecule's
  own accession and to the accession of the molecule's parent (the
  hierarchy's parent linked back to the molecule dictionary), and states one
  row per warning with the deduplicated ``chembl_ids`` array: the molecule's
  own accession first, then its parent's, nulls dropped, so a warning stated
  for a salt is also read under the parent drug;
* ``collect_warning_references`` reads the per-warning rows joined to the
  reference rows and states one row per warning with the references as three
  positionally corresponding arrays — identifier, source and URL — in the
  order ChEMBL's reference table states them (its reference identifier
  order); a warning ChEMBL states no reference for carries empty arrays;
* ``deduplicate_warnings`` merges the warnings the release merges: warnings
  carrying identical information for the same drug — identical on every
  display field and on the references — are one warning, keyed by the lowest
  ChEMBL warning identifier of the merged set, carrying the union of the
  merged warnings' accessions. Warnings differing in any display field or in
  their references stay separate.

The operations state no scope: which warnings reach them, and which
molecules and references are joined, are declared in the row sources that
feed them.
"""

from collections.abc import Sequence

from ekatlas import (
    Array,
    Nullable,
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class WarningIds(Shape):
    warning_id: Selection[int]
    warning_type: Selection[Nullable[str]]
    warning_class: Selection[Nullable[str]]
    warning_country: Selection[Nullable[str]]
    warning_description: Selection[Nullable[str]]
    warning_year: Selection[Nullable[int]]
    efo_term: Selection[Nullable[str]]
    efo_id: Selection[Nullable[str]]
    efo_id_for_warning_class: Selection[Nullable[str]]
    chembl_ids: Selection[Array[str]]


class WarningWithReferences(Shape):
    warning_id: Selection[int]
    warning_type: Selection[Nullable[str]]
    warning_class: Selection[Nullable[str]]
    warning_country: Selection[Nullable[str]]
    warning_description: Selection[Nullable[str]]
    warning_year: Selection[Nullable[int]]
    efo_term: Selection[Nullable[str]]
    efo_id: Selection[Nullable[str]]
    efo_id_for_warning_class: Selection[Nullable[str]]
    chembl_ids: Selection[Array[str]]
    reference_ids: Selection[Array[str]]
    reference_sources: Selection[Array[str]]
    reference_urls: Selection[Array[str]]


class DeduplicatedWarnings(Shape):
    id: Selection[int]
    chembl_ids: Selection[Array[str]]
    toxicity_class: Selection[Nullable[str]]
    country: Selection[Nullable[str]]
    description: Selection[Nullable[str]]
    reference_ids: Selection[Array[str]]
    reference_sources: Selection[Array[str]]
    reference_urls: Selection[Array[str]]
    warning_type: Selection[Nullable[str]]
    year: Selection[Nullable[int]]
    efo_term: Selection[Nullable[str]]
    efo_id: Selection[Nullable[str]]
    efo_id_for_warning_class: Selection[Nullable[str]]


COLLECT_WARNING_IDS = RelationOperationSpec(
    name="collect_warning_ids",
    output=WarningIds,
    grain="one_per_input_row",
)

collect_warning_ids = RelationOperation(COLLECT_WARNING_IDS)

COLLECT_WARNING_REFERENCES = RelationOperationSpec(
    name="collect_warning_references",
    output=WarningWithReferences,
    grain="one_per_group",
)

collect_warning_references = RelationOperation(COLLECT_WARNING_REFERENCES)

DEDUPLICATE_WARNINGS = RelationOperationSpec(
    name="deduplicate_warnings",
    output=DeduplicatedWarnings,
    grain="one_per_group",
)

deduplicate_warnings = RelationOperation(DEDUPLICATE_WARNINGS)


class CollectWarningIdsEmitter:
    """Emit the per-warning accessions over the joined warning rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left"."left".warning_id AS warning_id,
    "left"."left".warning_type AS warning_type,
    "left"."left".warning_class AS warning_class,
    "left"."left".warning_country AS warning_country,
    "left"."left".warning_description AS warning_description,
    "left"."left".warning_year AS warning_year,
    "left"."left".efo_term AS efo_term,
    "left"."left".efo_id AS efo_id,
    "left"."left".efo_id_for_warning_class AS efo_id_for_warning_class,
    array_distinct(array_filter(
        ["left"."right".chembl_id, "right"."right".chembl_id],
        lambda x: x IS NOT NULL
    )) AS chembl_ids
FROM {relation}
"""


class CollectWarningReferencesEmitter:
    """Emit the per-warning reference arrays over the joined rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
SELECT
    "left".warning_id AS warning_id,
    "left".warning_type AS warning_type,
    "left".warning_class AS warning_class,
    "left".warning_country AS warning_country,
    "left".warning_description AS warning_description,
    "left".warning_year AS warning_year,
    "left".efo_term AS efo_term,
    "left".efo_id AS efo_id,
    "left".efo_id_for_warning_class AS efo_id_for_warning_class,
    "left".chembl_ids AS chembl_ids,
    COALESCE(list("right".ref_id ORDER BY "right".warnref_id)
        FILTER (WHERE "right".warnref_id IS NOT NULL),
        []::VARCHAR[]) AS reference_ids,
    COALESCE(list("right".ref_type ORDER BY "right".warnref_id)
        FILTER (WHERE "right".warnref_id IS NOT NULL),
        []::VARCHAR[]) AS reference_sources,
    COALESCE(list("right".ref_url ORDER BY "right".warnref_id)
        FILTER (WHERE "right".warnref_id IS NOT NULL),
        []::VARCHAR[]) AS reference_urls
FROM {relation}
GROUP BY
    "left".warning_id, "left".warning_type, "left".warning_class,
    "left".warning_country, "left".warning_description, "left".warning_year,
    "left".efo_term, "left".efo_id, "left".efo_id_for_warning_class,
    "left".chembl_ids
"""


class DeduplicateWarningsEmitter:
    """Emit the deduplicated warnings over the per-warning rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH exploded AS (
    SELECT
        warning_type, warning_class, warning_country, warning_description,
        warning_year, efo_term, efo_id, efo_id_for_warning_class,
        reference_ids, reference_sources, reference_urls,
        warning_id,
        c AS chembl_id
    FROM {relation}, unnest(
        CASE WHEN len(chembl_ids) = 0
             THEN [NULL::VARCHAR] ELSE chembl_ids END
    ) AS t(c)
)
SELECT
    min(warning_id) AS id,
    array_sort(COALESCE(list(DISTINCT chembl_id)
        FILTER (WHERE chembl_id IS NOT NULL),
        []::VARCHAR[])) AS chembl_ids,
    warning_class AS toxicity_class,
    warning_country AS country,
    warning_description AS description,
    reference_ids, reference_sources, reference_urls,
    warning_type AS warning_type,
    warning_year AS year,
    efo_term, efo_id, efo_id_for_warning_class
FROM exploded
GROUP BY
    warning_type, warning_class, warning_country, warning_description,
    warning_year, efo_term, efo_id, efo_id_for_warning_class,
    reference_ids, reference_sources, reference_urls
"""


__all__ = [
    "COLLECT_WARNING_IDS",
    "COLLECT_WARNING_REFERENCES",
    "DEDUPLICATE_WARNINGS",
    "CollectWarningIdsEmitter",
    "CollectWarningReferencesEmitter",
    "DeduplicateWarningsEmitter",
    "DeduplicatedWarnings",
    "WarningIds",
    "WarningWithReferences",
    "collect_warning_ids",
    "collect_warning_references",
    "deduplicate_warnings",
]
