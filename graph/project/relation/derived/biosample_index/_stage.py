"""The per-graph index rows and the merge the biosample index composes.

Each pinned biosample graph's nodes are flattened to the index shape — the
identifier with the release's two prefixes stripped, the name (the label, or
the identifier where no label is stated), the description, and the
cross-reference and synonym structs the node's meta states — and ranked by
merge order: Uberon first, the EFO cell terms second, the Cell Ontology last.
The EFO graph contributes only the terms the cell root CL_0000000 dominates
through is_a and part-of ancestry; the other two graphs contribute every
node they state. The ranked rows are then merged into one row per identifier:
scalars take the first present value in merge order, lists are the
deduplicated union of the stated item values.

The casts below bridge the union's nominal type annotation: the three
stages' rows are structurally identical, and the runtime checks that.
"""

from typing import cast

from ekatlas import (
    DEFAULT_OPERATIONS,
    Definition,
    Nullable,
    Operation,
    Omitted,
    RowSource,
    Selection,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.modules.merge_biosample_indices import merge_biosample_indices
from project.modules.transitive_closure import transitive_closure
from project.relation.source.biosample_cl_node import BiosampleClNode
from project.relation.source.biosample_efo_edge import BiosampleEfoEdge
from project.relation.source.biosample_efo_node import BiosampleEfoNode
from project.relation.source.biosample_uberon_node import BiosampleUberonNode

#: The two URL prefixes the release strips, wherever they occur.
PURL_PREFIX = "http://purl.obolibrary.org/obo/"
EFO_URL_PREFIX = "http://www.ebi.ac.uk/efo/"

coalesce_names: Operation[
    [Selection[Nullable[str]], Selection[Nullable[str]]],
    str,
] = Operation(DEFAULT_OPERATIONS["coalesce"])


def _strip_ids(url: Selection[Nullable[str]]) -> Selection[str]:
    return url.alter_rows().drop_null().replace(
        PURL_PREFIX, "",
    ).replace(EFO_URL_PREFIX, "")


uberon_node_rows = BiosampleUberonNode.row_source()
cl_node_rows = BiosampleClNode.row_source()


class UberonIndexRows(Stage(uberon_node_rows)):
    options = StageOptions(
        name="biosample_uberon_index_rows",
        definition=Definition(
            grain=(
                "one row per node the pinned Uberon export states, "
                "flattened to the index shape the merge reads"
            ),
            identity=("id",),
        ),
    )
    id = computed_field(
        _strip_ids(uberon_node_rows.shape.id),
        meaning=Omitted,
    )
    name = computed_field(
        coalesce_names(
            uberon_node_rows.shape.lbl,
            _strip_ids(uberon_node_rows.shape.id),
        ),
        meaning=Omitted,
    )
    description = computed_field(
        uberon_node_rows.shape.meta
        .extract(lambda meta: meta.definition)
        .extract(lambda definition: definition.val),
        meaning=Omitted,
    )
    xrefs = computed_field(
        uberon_node_rows.shape.meta.extract(lambda meta: meta.xrefs),
        meaning=Omitted,
    )
    synonyms = computed_field(
        uberon_node_rows.shape.meta.extract(lambda meta: meta.synonyms),
        meaning=Omitted,
    )
    source_rank = computed_field(value_expression(1), meaning=Omitted)


efo_parent_rows = BiosampleEfoEdge.row_source().where(
    lambda edge: edge.pred.alter_rows().drop_null().equals("is_a")
    .or_(
        edge.pred.alter_rows().drop_null()
        .equals("http://purl.obolibrary.org/obo/BFO_0000050"),
    ),
)


class EfoParentPairs(Stage(efo_parent_rows)):
    options = StageOptions(
        name="biosample_efo_parent_pairs",
        definition=Definition(
            grain=(
                "one row per is_a or part-of edge the pinned biosample EFO "
                "export states, both sides' identifiers stripped of the two "
                "prefixes the release strips"
            ),
            identity=("term", "parent"),
        ),
    )
    term = computed_field(
        _strip_ids(efo_parent_rows.shape.sub),
        meaning=Omitted,
    )
    parent = computed_field(
        _strip_ids(efo_parent_rows.shape.obj),
        meaning=Omitted,
    )


efo_closure_rows = EfoParentPairs.row_source().custom_op(transitive_closure)

efo_cell_terms = efo_closure_rows.where(
    lambda pair: pair.ancestor.equals("CL_0000000"),
).distinct()

efo_cell_node_rows = BiosampleEfoNode.row_source().join(
    efo_cell_terms,
    on=lambda node, cell: (
        _strip_ids(node.id),
        cell.term,
    ),
    how="inner",
)


class EfoCellsIndexRows(Stage(efo_cell_node_rows)):
    options = StageOptions(
        name="biosample_efo_cells_index_rows",
        definition=Definition(
            grain=(
                "one row per EFO node the cell root dominates, flattened to "
                "the index shape the merge reads"
            ),
            identity=("id",),
        ),
    )
    id = computed_field(
        _strip_ids(
            efo_cell_node_rows.shape.left.extract(lambda node: node.id),
        ),
        meaning=Omitted,
    )
    name = computed_field(
        coalesce_names(
            efo_cell_node_rows.shape.left.extract(
                lambda node: node.lbl,
            ),
            _strip_ids(
                efo_cell_node_rows.shape.left.extract(lambda node: node.id),
            ),
        ),
        meaning=Omitted,
    )
    description = computed_field(
        efo_cell_node_rows.shape.left
        .extract(lambda node: node.meta)
        .extract(lambda meta: meta.definition)
        .extract(lambda definition: definition.val),
        meaning=Omitted,
    )
    xrefs = computed_field(
        efo_cell_node_rows.shape.left
        .extract(lambda node: node.meta)
        .extract(lambda meta: meta.xrefs),
        meaning=Omitted,
    )
    synonyms = computed_field(
        efo_cell_node_rows.shape.left
        .extract(lambda node: node.meta)
        .extract(lambda meta: meta.synonyms),
        meaning=Omitted,
    )
    source_rank = computed_field(value_expression(2), meaning=Omitted)


class ClIndexRows(Stage(cl_node_rows)):
    options = StageOptions(
        name="biosample_cl_index_rows",
        definition=Definition(
            grain=(
                "one row per node the pinned Cell Ontology export states, "
                "flattened to the index shape the merge reads"
            ),
            identity=("id",),
        ),
    )
    id = computed_field(
        _strip_ids(cl_node_rows.shape.id),
        meaning=Omitted,
    )
    name = computed_field(
        coalesce_names(
            cl_node_rows.shape.lbl,
            _strip_ids(cl_node_rows.shape.id),
        ),
        meaning=Omitted,
    )
    description = computed_field(
        cl_node_rows.shape.meta
        .extract(lambda meta: meta.definition)
        .extract(lambda definition: definition.val),
        meaning=Omitted,
    )
    xrefs = computed_field(
        cl_node_rows.shape.meta.extract(lambda meta: meta.xrefs),
        meaning=Omitted,
    )
    synonyms = computed_field(
        cl_node_rows.shape.meta.extract(lambda meta: meta.synonyms),
        meaning=Omitted,
    )
    source_rank = computed_field(value_expression(3), meaning=Omitted)


merged_rows = (
    UberonIndexRows.row_source()
    .union(
        cast("RowSource[UberonIndexRows]", EfoCellsIndexRows.row_source()),
    )
    .union(
        cast("RowSource[UberonIndexRows]", ClIndexRows.row_source()),
    )
    .custom_op(merge_biosample_indices)
)