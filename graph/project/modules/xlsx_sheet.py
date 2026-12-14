"""Decode one sheet of a zip-compressed XLSX workbook a project asset names.

The workbook is a zip of XML parts; the asset member names the workbook and,
after ``#``, the sheet and the pipe-separated sheet header texts whose
columns the step decodes, in the order the relation declares them
(``probes.xlsx#PROBES TARGETS:pdid|target|gene_name``). The planner emits
one no-input step per asset table whose layout marks this format and fails
when the member's header count and the relation's declared column count
disagree; the executor resolves each member header against the sheet's own
header row — failing when the sheet states no such header — reads the cells
under it, resolves shared-string and inline values to the text they state,
and writes the rows to a temporary file the engine reads under the declared
column names and types. It decodes and casts only: it never filters, joins,
infers or reshapes, and the column assignment is positional — a workbook
whose header order changed would misread unless the member is reordered with
it.
"""

import csv
import re
import shutil
import tempfile
import zipfile
from collections.abc import Mapping, Sequence
from typing import Any
from xml.etree import ElementTree

from ekatlas.distribution.interpreter.model.public import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import asset_tables
from ekatlas.distribution.service.internal.emission import canonical_sql_type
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
from ekatlas.kernel.model.internal.types.dto import UnitTypeDTO
from ekatlas.kernel.service.internal.types import (
    type_from_document,
    type_to_document,
    type_to_dto,
)

#: The asset layout format this adapter decodes; the shipped readers skip it.
XLSX_SHEET_FORMAT = "xlsx-sheet"

XLSX_SHEET_KIND = InstructionKind("xlsx_sheet", "duckdb")

_WORKSHEET_REL_TYPE = (
    "http://schemas.openxmlformats.org/officeDocument/"
    "2006/relationships/worksheet"
)


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the XLSX sheet instruction field {key!r} must be a "
            "non-empty string"
        )
    return value


def _sql_type(column: Mapping[str, Any]) -> str:
    document = column.get("logical_type")
    if not isinstance(document, dict):
        raise ValueError(
            f"the column {column.get('name')!r} declares no logical type"
        )
    logical = type_from_document(dict(document))
    if not isinstance(logical, UnitTypeDTO):
        raise ValueError(
            f"the XLSX sheet decoder casts declared scalar columns only; "
            f"{column.get('name')!r} declares {document!r}"
        )
    return canonical_sql_type(logical.name)


def _local_tag(element: ElementTree.Element) -> str:
    tag = element.tag
    return tag.split("}", 1)[1] if isinstance(tag, str) and "}" in tag else tag


def _column_index(letters: str) -> int:
    index = 0
    for character in letters:
        if not character.isalpha():
            raise ValueError(
                f"the cell reference {letters!r} states no column letters"
            )
        index = index * 26 + (ord(character.upper()) - 64)
    return index


def _shared_strings(archive: zipfile.ZipFile) -> list[str]:
    with archive.open("xl/sharedStrings.xml") as handle:
        document = ElementTree.parse(handle)
    strings: list[str] = []
    for item in document.getroot():
        if _local_tag(item) != "si":
            continue
        parts = [
            node.text or ""
            for node in item.iter()
            if _local_tag(node) == "t"
        ]
        strings.append("".join(parts))
    return strings


def _sheet_part(archive: zipfile.ZipFile, sheet_name: str) -> str:
    with archive.open("xl/workbook.xml") as handle:
        workbook = ElementTree.parse(handle)
    relationship_id = None
    for sheet in workbook.getroot().iter():
        if _local_tag(sheet) != "sheet":
            continue
        if sheet.attrib.get("name") != sheet_name:
            continue
        relationship_id = next(
            (
                value
                for key, value in sheet.attrib.items()
                if key.rsplit("}", 1)[-1] == "id"
            ),
            None,
        )
        break
    if relationship_id is None:
        raise ValueError(
            f"the workbook states no sheet named {sheet_name!r}"
        )
    with archive.open("xl/_rels/workbook.xml.rels") as handle:
        relationships = ElementTree.parse(handle)
    for relationship in relationships.getroot():
        if _local_tag(relationship) != "Relationship":
            continue
        if (
            relationship.attrib.get("Id") != relationship_id
            or relationship.attrib.get("Type") != _WORKSHEET_REL_TYPE
        ):
            continue
        target = relationship.attrib.get("Target") or ""
        return target.lstrip("/") if target.startswith("/") else f"xl/{target}"
    raise ValueError(
        f"the workbook's relationship part names no worksheet for "
        f"{relationship_id!r}"
    )


def _cell_text(cell: ElementTree.Element, shared: Sequence[str]) -> str:
    cell_type = cell.attrib.get("t", "")
    if cell_type == "inlineStr":
        return "".join(
            node.text or ""
            for node in cell.iter()
            if _local_tag(node) == "t"
        )
    value = next(
        (node.text or "" for node in cell if _local_tag(node) == "v"),
        None,
    )
    if value is None:
        return ""
    if cell_type == "s":
        index = int(value)
        if index < 0 or index >= len(shared):
            raise ValueError(
                f"the shared-string table states no entry {index}"
            )
        return shared[index]
    return value


def _member_part(member: str) -> tuple[str, str]:
    """Split an asset member into its workbook path and its sheet part."""
    workbook, separator, rest = member.partition("#")
    if not separator:
        raise ValueError(
            f"the asset member {member!r} names no sheet; the member must "
            f"name the workbook and, after '#', the sheet and its header "
            f"texts"
        )
    return workbook, rest


def _sheet_and_headers(rest: str) -> tuple[str, list[str]]:
    sheet, separator, headers = rest.partition(":")
    if not separator:
        raise ValueError(
            f"the asset member states the sheet {sheet!r} but no header "
            f"texts; the member must name the columns the relation reads"
        )
    names = [name for name in headers.split("|")]
    if not names or any(not name for name in names):
        raise ValueError(
            f"the asset member's header list states an empty header text"
        )
    return sheet, names


def _stated_rows(
    location: str, sheet_name: str, headers: Sequence[str],
) -> list[list[str]]:
    """Read one sheet's rows under its stated header texts."""
    with zipfile.ZipFile(location) as archive:
        shared = _shared_strings(archive)
        part = _sheet_part(archive, sheet_name)
        with archive.open(part) as handle:
            document = ElementTree.parse(handle)
    sheet_data = next(
        (
            node
            for node in document.getroot()
            if _local_tag(node) == "sheetData"
        ),
        None,
    )
    if sheet_data is None:
        raise ValueError(f"the sheet {sheet_name!r} states no rows")
    sheet_header: dict[str, int] = {}
    data_rows: list[list[str]] = []
    for row_number, row in enumerate(
        (node for node in sheet_data if _local_tag(node) == "row"),
        start=1,
    ):
        stated: dict[int, str] = {}
        for cell in (node for node in row if _local_tag(node) == "c"):
            reference = cell.attrib.get("r") or ""
            letters = re.match(r"^[A-Za-z]+", reference)
            if letters is None:
                raise ValueError(
                    f"the cell {reference!r} states no column reference"
                )
            stated[_column_index(letters.group(0))] = _cell_text(cell, shared)
        if row_number == 1:
            for index, text in stated.items():
                sheet_header.setdefault(text, index)
            continue
        data_rows.append([stated.get(index, "") for index in _indexes(
            sheet_header, headers, sheet_name,
        )])
    return data_rows


def _indexes(
    sheet_header: Mapping[str, int], headers: Sequence[str],
    sheet_name: str,
) -> list[int]:
    indexes: list[int] = []
    for name in headers:
        if name not in sheet_header:
            raise ValueError(
                f"the sheet {sheet_name!r}'s header states no column "
                f"named {name!r}; the declaration and the workbook disagree"
            )
        indexes.append(sheet_header[name])
    return indexes


class XlsxSheetPlanner:
    """Plan one no-input step per XLSX sheet member the graph reads."""

    component_id = "xlsx_sheet"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != XLSX_SHEET_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                raise ValueError(
                    f"the XLSX asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the "
                    f"asset disagree"
                )
            workbook, rest = _member_part(member)
            sheet, headers = _sheet_and_headers(rest)
            if len(headers) != len(table.columns):
                raise ValueError(
                    f"the asset member for relation "
                    f"{table.relation_name!r} states {len(headers)} header "
                    f"texts but the relation declares {len(table.columns)} "
                    f"columns; the declaration and the asset disagree"
                )
            locator = (layout.locator or "").rstrip("/")
            steps.append(Step(
                component=self.component_id,
                name=f"xlsx_sheet.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(XLSX_SHEET_KIND, {
                    "relation": table.relation,
                    "location": f"{locator}/{workbook}",
                    "sheet": sheet,
                    "headers": "|".join(headers),
                    "columns": [
                        {
                            "name": column.name,
                            "logical_type": type_to_document(
                                type_to_dto(column.logical_type),
                            ),
                        }
                        for column in table.columns
                    ],
                }),
            ))
        return tuple(steps)


class XlsxSheetExecutor:
    """Decode one workbook sheet into the table its relation declares."""

    kinds = (XLSX_SHEET_KIND,)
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
            sheet = _text(payload, "sheet")
            headers_text = _text(payload, "headers")
            headers = headers_text.split("|")
            if not headers or any(not header for header in headers):
                raise ValueError(
                    "an XLSX sheet instruction requires a non-empty "
                    "'headers' payload of pipe-separated header texts"
                )
            columns = payload.get("columns")
            if not isinstance(columns, list) or not columns:
                raise ValueError(
                    "an XLSX sheet instruction requires a non-empty "
                    "'columns' payload"
                )
            names: list[str] = []
            typed: list[str] = []
            for column in columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "an XLSX sheet instruction column declaration must "
                        "be an object"
                    )
                names.append(_text(column, "name"))
                typed.append(f"'{names[-1]}': '{_sql_type(column)}'")
            data_rows = _stated_rows(location, sheet, headers)
            temporary = tempfile.mkdtemp(prefix="ekatlas_xlsx_")
            try:
                flat_path = f"{temporary}/{relation}.csv"
                with open(flat_path, "w", newline="") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(names)
                    writer.writerows(data_rows)
                sql = (
                    "SELECT * FROM read_csv("
                    f"'{flat_path}', header=true, "
                    f"columns={{{', '.join(typed)}}})"
                )
                reference = service.relations.materialize(
                    relation, sql,
                )
            finally:
                shutil.rmtree(temporary, ignore_errors=True)
            return succeeded(context, reference)
        finally:
            service.engine.finish_step()


__all__ = [
    "XLSX_SHEET_FORMAT",
    "XLSX_SHEET_KIND",
    "XlsxSheetExecutor",
    "XlsxSheetPlanner",
]
