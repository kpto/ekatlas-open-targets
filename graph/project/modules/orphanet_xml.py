"""Decode the pinned Orphanet JDBOR XML disorder-gene association document.

The Orphanet ``en_product`` export nests each disorder's gene associations
inside a ``DisorderGeneAssociationList``; each association states one gene with
its synonym and external-reference lists, an association type and status, and a
validation source. The planner emits one no-input step per asset table whose
layout marks this format; the executor walks the document with a standard
XML parser, checks every ``count`` attribute the document states against the
elements it contains, and decodes each association into one row. It decodes and
preserves: the disorder context repeats per association as the document states
it, the gene's synonyms and external references stay nested lists, an optional
identity the document omits stays absent, and an empty validation source stays
null. It fails on any count mismatch or missing required element; it never
filters, joins, flattens a nested list or reshapes the grain.
"""

import xml.etree.ElementTree as ElementTree
from collections.abc import Mapping, Sequence
from typing import Any

from ekatlas.distribution.interpreter.model.public import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import asset_tables
from ekatlas.kernel import (
    DisruptedExecutionContext,
    ExecutionContext,
    Instruction,
    InstructionKind,
    Output,
    PlanContext,
    Step,
    StepOutcome,
)

#: The asset layout format this adapter decodes; the shipped readers skip it.
ORPHANET_XML_FORMAT = "orphanet-xml"

ORPHANET_XML_KIND = InstructionKind("orphanet_xml", "duckdb")


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the Orphanet XML instruction field {key!r} must be a non-empty "
            f"string"
        )
    return value


def _element_text(element: ElementTree.Element | None) -> str | None:
    """The stripped text an element states, or None when it states none."""
    if element is None or element.text is None:
        return None
    text = element.text.strip()
    return text or None


def _integer_attribute(
    element: ElementTree.Element | None, name: str, where: str,
) -> int | None:
    """The integer attribute an element states, or None when it states none."""
    if element is None:
        return None
    value = element.get(name)
    if value is None:
        return None
    try:
        return int(value)
    except ValueError as error:
        raise ValueError(
            f"{where} states a non-integer {name!r} attribute {value!r}"
        ) from error


def _checked_children(
    parent: ElementTree.Element | None, tag: str, where: str,
) -> list[ElementTree.Element]:
    """The children of one element, checked against its stated count."""
    if parent is None:
        return []
    children = parent.findall(tag)
    stated = parent.get("count")
    if stated is not None:
        try:
            expected = int(stated)
        except ValueError as error:
            raise ValueError(
                f"{where} states a non-integer count attribute {stated!r}"
            ) from error
        if len(children) != expected:
            raise ValueError(
                f"{where} states {expected} {tag} element(s) but contains "
                f"{len(children)}"
            )
    return children


def _decode_associations(location: str) -> list[dict[str, Any]]:
    """Decode one JDBOR document into its stated disorder-gene associations."""
    tree = ElementTree.parse(location)
    root = tree.getroot()
    disorder_list = root.find("DisorderList")
    if disorder_list is None:
        raise ValueError(
            f"the Orphanet document at '{location}' states no DisorderList"
        )
    disorders = _checked_children(
        disorder_list, "Disorder", "the DisorderList",
    )
    rows: list[dict[str, Any]] = []
    for disorder in disorders:
        disorder_where = f"disorder id={disorder.get('id')!r}"
        associations = _checked_children(
            disorder.find("DisorderGeneAssociationList"),
            "DisorderGeneAssociation",
            disorder_where,
        )
        disorder_id = _integer_attribute(
            disorder, "id", disorder_where,
        )
        orpha_code = _element_text(disorder.find("OrphaCode"))
        disorder_name = _element_text(disorder.find("Name"))
        for association in associations:
            gene = association.find("Gene")
            gene_where = f"{disorder_where}, gene id={gene.get('id')!r}" \
                if gene is not None else disorder_where
            synonyms = [
                {
                    "lang": synonym.get("lang"),
                    "name": _element_text(synonym),
                }
                for synonym in _checked_children(
                    gene.find("SynonymList") if gene is not None else None,
                    "Synonym", gene_where,
                )
            ]
            external_references = [
                {
                    "id": _integer_attribute(
                        reference, "id", f"{gene_where}, external reference",
                    ),
                    "source": _element_text(reference.find("Source")),
                    "reference": _element_text(reference.find("Reference")),
                }
                for reference in _checked_children(
                    gene.find("ExternalReferenceList")
                    if gene is not None else None,
                    "ExternalReference", gene_where,
                )
            ]
            association_type = association.find("DisorderGeneAssociationType")
            association_status = association.find(
                "DisorderGeneAssociationStatus",
            )
            validation = _element_text(
                association.find("SourceOfValidation"),
            )
            rows.append({
                "disorder_id": disorder_id,
                "orpha_code": orpha_code,
                "disorder_name": disorder_name,
                "gene_id": _integer_attribute(gene, "id", gene_where),
                "gene_name": (
                    _element_text(gene.find("Name")) if gene is not None
                    else None
                ),
                "gene_symbol": (
                    _element_text(gene.find("Symbol")) if gene is not None
                    else None
                ),
                "gene_synonyms": synonyms,
                "gene_external_references": external_references,
                "association_type_id": _integer_attribute(
                    association_type, "id", f"{gene_where}, association type",
                ),
                "association_type_name": (
                    _element_text(association_type.find("Name"))
                    if association_type is not None else None
                ),
                "association_status_id": _integer_attribute(
                    association_status, "id",
                    f"{gene_where}, association status",
                ),
                "association_status_name": (
                    _element_text(association_status.find("Name"))
                    if association_status is not None else None
                ),
                "source_of_validation": validation,
            })
    return rows


def _render(value: Any) -> str:
    """One decoded value as the SQL literal its type states."""
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, int):
        return f"CAST({value} AS BIGINT)"
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    if isinstance(value, (list, tuple)):
        if not value:
            return "[]"
        return "[" + ", ".join(_render(item) for item in value) + "]"
    if isinstance(value, dict):
        return "{" + ", ".join(
            f"{key}: {_render(item)}" for key, item in value.items()
        ) + "}"
    raise TypeError(f"cannot decode a value of type {type(value)!r}")


class OrphanetXmlPlanner:
    """Plan one no-input step per Orphanet XML member the graph reads."""

    component_id = "orphanet_xml"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != ORPHANET_XML_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the Orphanet XML asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    f"disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"orphanet_xml.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(ORPHANET_XML_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{member.lstrip('/')}",
                    "columns": [column.name for column in table.columns],
                }),
            ))
        return tuple(steps)


class OrphanetXmlExecutor:
    """Decode one Orphanet XML member into the table its relation declares."""

    kinds = (ORPHANET_XML_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        service = context.resources.get(DuckDbService)
        try:
            if isinstance(context, DisruptedExecutionContext):
                return skipped(context)
            payload = instruction_payload(instruction)
            relation = _text(payload, "relation")
            location = _text(payload, "location")
            columns = payload.get("columns")
            if not isinstance(columns, list) or not columns:
                raise ValueError(
                    "an Orphanet XML instruction requires a non-empty "
                    "'columns' payload"
                )
            # The planner sends the declared column names; the decode is keyed
            # by the association's own stated fields, not by position.
            names: list[str] = []
            for column in columns:
                if isinstance(column, str):
                    names.append(column)
                elif isinstance(column, Mapping):
                    names.append(_text(column, "name"))
                else:
                    raise ValueError(
                        "an Orphanet XML column declaration must be a name or "
                        "an object"
                    )
            rows = _decode_associations(location)
            if not rows:
                raise ValueError(
                    f"the Orphanet document at '{location}' states no disorder-"
                    f"gene associations"
                )
            decoded = rows[0]
            for name in names:
                if name not in decoded:
                    raise ValueError(
                        f"the Orphanet decoder states no field {name!r}; the "
                        f"declaration and the document disagree"
                    )
            value_rows = ",\n".join(
                "(" + ", ".join(_render(row[name]) for name in names) + ")"
                for row in rows
            )
            aliased = ", ".join(
                '"' + name.replace('"', '""') + '"' for name in names
            )
            sql = (
                f"SELECT * FROM (VALUES\n{value_rows}\n) AS t({aliased})"
            )
            reference = service.relations.materialize(relation, sql)
            return succeeded(context, reference)
        finally:
            service.engine.finish_step()


__all__ = [
    "ORPHANET_XML_FORMAT",
    "ORPHANET_XML_KIND",
    "OrphanetXmlExecutor",
    "OrphanetXmlPlanner",
]
