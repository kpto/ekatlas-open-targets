"""Decode one table of the pinned ChEMBL PostgreSQL dump archive.

The archive is a PostgreSQL custom-format pg_dump nested in a tar: only a
PostgreSQL client tool reads it. The planner emits one no-input step per
asset table whose layout marks this format; the executor stages the dump
member, restores the one table into a scratch PostgreSQL cluster it owns
for the step, exports the table's declared columns to Parquet through the
engine's PostgreSQL scanner, verifies the row count against the restored
table, and registers the Parquet file as the relation's view. The decode
changes nothing: the rows leave the cluster as the dump states them, cast
only to the declared column types. The executor fails on any mismatch
between the archive, the restore and the declaration.

The step needs a PostgreSQL client toolchain (initdb, pg_ctl, createdb,
pg_restore, psql) at the binary directory the composition names; it
creates and tears down its own cluster per step and keeps nothing but the
Parquet file.
"""

from collections.abc import Mapping, Sequence
import shutil
import subprocess
import zlib
from pathlib import Path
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
CHEMBL_DUMP_FORMAT = "chembl-pg-dump"

CHEMBL_DUMP_KIND = InstructionKind("chembl_dump", "duckdb")

#: The port range the scratch clusters bind; each table takes a stable port
#: from its name, and each step owns its socket directory, so one step's
#: cluster — or a server a failed step left behind — never blocks another.
_PORT_BASE = 55440
_PORT_SPAN = 50

#: Seconds one decode command may run before the step fails.
_COMMAND_TIMEOUT_SECONDS = 3600


def _text(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"the ChEMBL dump instruction field {key!r} must be a non-empty "
            "string"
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
            "the ChEMBL dump decoder casts declared scalar columns only; "
            f"{column.get('name')!r} declares {document!r}"
        )
    return canonical_sql_type(logical.name)


def _run(arguments: Sequence[str], what: str) -> str:
    """Run one decode command; fail with its output when it fails."""
    completed = subprocess.run(
        list(arguments),
        capture_output=True,
        text=True,
        timeout=_COMMAND_TIMEOUT_SECONDS,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            f"the ChEMBL dump decode failed to {what} "
            f"(exit {completed.returncode}): "
            f"{completed.stderr.strip()[-2000:] or completed.stdout.strip()[-2000:]}"
        )
    return completed.stdout


def _table_port(table: str) -> int:
    """The stable port one table's scratch cluster binds."""
    return _PORT_BASE + zlib.crc32(table.encode()) % _PORT_SPAN


def _stage_dump(archive: str, member: str, scratch: Path) -> Path:
    """Extract the dump member from the archive unless it is staged."""
    staged = scratch / member
    if staged.exists():
        return staged
    _run(
        ["tar", "-xzf", archive, "-C", str(scratch), member],
        f"extract the dump member {member} from the archive",
    )
    if not staged.exists():
        raise RuntimeError(
            f"the archive states no member {member!r} to extract"
        )
    return staged


def _decode(
    pg_bin: Path,
    dump: Path,
    table: str,
    scratch: Path,
    columns: Sequence[Mapping[str, str]],
    parquet: Path,
) -> None:
    """Restore the table, export its declared columns, verify the count.

    The scratch cluster lives only for this call: it is stopped and removed
    whichever way the decode goes. The export reads the restored table
    through the engine's PostgreSQL scanner, casting each declared column
    to its declared SQL type, and the step fails unless the exported row
    count equals the restored table's.
    """
    cluster = scratch / f"pgdata_{table}"
    sock_dir = scratch / f"sock_{table}"
    port = _table_port(table)
    if cluster.exists():
        shutil.rmtree(cluster)
    if sock_dir.exists():
        shutil.rmtree(sock_dir)
    sock_dir.mkdir()
    log_file = scratch / f"pg_{table}.log"
    if log_file.exists():
        log_file.unlink()
    _run(
        [
            str(pg_bin / "initdb"), "-D", str(cluster), "-U", "postgres",
            "-E", "UTF8", "--no-locale",
        ],
        "initialize the scratch cluster",
    )
    try:
        _run(
            [
                str(pg_bin / "pg_ctl"), "-D", str(cluster),
                "-o", f"-k {sock_dir} -p {port} -c listen_addresses=''",
                "-l", str(log_file), "start",
            ],
            "start the scratch cluster",
        )
    except RuntimeError:
        detail = (
            log_file.read_text()[-2000:] if log_file.exists() else ""
        )
        raise RuntimeError(
            f"the scratch cluster for {table} would not start; "
            f"its log ends: {detail}"
        ) from None
    try:
        _run(
            [
                str(pg_bin / "createdb"), "-h", str(sock_dir), "-p", str(port),
                "-U", "postgres", "chembl37",
            ],
            "create the scratch database",
        )
        _run(
            [
                str(pg_bin / "pg_restore"), "--no-owner", "-d", "chembl37",
                "-h", str(sock_dir), "-p", str(port), "-U", "postgres",
                "-t", table, str(dump),
            ],
            f"restore the table {table} from the dump",
        )
        restored = int(_run(
            [
                str(pg_bin / "psql"), "-h", str(sock_dir), "-p", str(port),
                "-U", "postgres", "-d", "chembl37", "-tA",
                "-c", f"SELECT count(*) FROM {table};",
            ],
            f"count the restored table {table}",
        ).strip())
        import duckdb

        connection = duckdb.connect()
        try:
            try:
                connection.execute("LOAD postgres;")
            except duckdb.IOException:
                connection.execute("INSTALL postgres;")
                connection.execute("LOAD postgres;")
            connection.execute(
                "ATTACH 'host={sock} port={port} dbname=chembl37 "
                "user=postgres' AS chembl (TYPE postgres)".format(
                    sock=sock_dir, port=port,
                )
            )
            selected = ", ".join(
                f"CAST({column['name']} AS {column['sql_type']}) "
                f"AS {column['name']}"
                for column in columns
            )
            connection.execute(
                f"COPY (SELECT {selected} FROM chembl.public.{table}) "
                f"TO '{parquet}' (FORMAT PARQUET)"
            )
            exported = connection.execute(
                f"SELECT count(*) FROM '{parquet}'"
            ).fetchone()
        finally:
            connection.close()
        if exported is None or int(exported[0]) != restored:
            raise RuntimeError(
                f"the ChEMBL dump decode of {table} exported "
                f"{exported[0] if exported else None} rows but the restored "
                f"table states {restored}"
            )
    finally:
        try:
            _run(
                [str(pg_bin / "pg_ctl"), "-D", str(cluster), "stop", "-m",
                 "immediate"],
                "stop the scratch cluster",
            )
        except RuntimeError:
            pass
        shutil.rmtree(cluster, ignore_errors=True)
        shutil.rmtree(sock_dir, ignore_errors=True)


class ChemblDumpPlanner:
    """Plan one no-input step per ChEMBL dump table the graph reads."""

    component_id = "chembl_dump"
    version = "1"
    runtime_fields = ()

    def __init__(self, pg_bin: Path, scratch: Path) -> None:
        self._pg_bin = pg_bin
        self._scratch = scratch

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.format != CHEMBL_DUMP_FORMAT:
                continue
            source_table = layout.members.get(table.relation_name)
            if source_table is None:
                raise ValueError(
                    f"the ChEMBL dump asset names no member for relation "
                    f"{table.relation_name!r}; the declaration and the asset "
                    "disagree"
                )
            dump_member = layout.properties.get("dump_member")
            if not dump_member:
                raise ValueError(
                    "the ChEMBL dump asset declares no dump member; the "
                    "declaration and the asset disagree"
                )
            steps.append(Step(
                component=self.component_id,
                name=f"chembl_dump.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(CHEMBL_DUMP_KIND, {
                    "relation": table.relation,
                    "file_stem": table.relation_name,
                    "table": source_table,
                    "archive": layout.locator or "",
                    "dump_member": dump_member,
                    "pg_bin": str(self._pg_bin),
                    "scratch": str(self._scratch),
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


class ChemblDumpExecutor:
    """Decode one dump table into the table its relation declares."""

    kinds = (CHEMBL_DUMP_KIND,)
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
            file_stem = _text(payload, "file_stem")
            table = _text(payload, "table")
            archive = _text(payload, "archive")
            member = _text(payload, "dump_member")
            pg_bin = Path(_text(payload, "pg_bin"))
            scratch = Path(_text(payload, "scratch"))
            raw_columns = payload.get("columns")
            if not isinstance(raw_columns, list) or not raw_columns:
                raise ValueError(
                    "a ChEMBL dump instruction requires a non-empty "
                    "'columns' payload"
                )
            columns: list[dict[str, str]] = []
            for column in raw_columns:
                if not isinstance(column, Mapping):
                    raise ValueError(
                        "a ChEMBL dump instruction column declaration must "
                        "be an object"
                    )
                columns.append({
                    "name": _text(column, "name"),
                    "sql_type": _sql_type(column),
                })
            if not pg_bin.is_dir():
                raise RuntimeError(
                    "the ChEMBL dump decode needs the PostgreSQL client "
                    f"toolchain at {pg_bin}, which does not exist"
                )
            scratch.mkdir(parents=True, exist_ok=True)
            dump = _stage_dump(archive, member, scratch)
            parquet = scratch / f"{file_stem}.parquet"
            _decode(pg_bin, dump, table, scratch, columns, parquet)
            view = service.relations.view(
                relation, f"SELECT * FROM read_parquet('{parquet}')",
            )
            return succeeded(context, view)
        finally:
            service.engine.finish_step()


__all__ = [
    "CHEMBL_DUMP_FORMAT",
    "CHEMBL_DUMP_KIND",
    "ChemblDumpExecutor",
    "ChemblDumpPlanner",
]
