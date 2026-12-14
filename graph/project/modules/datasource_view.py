"""Write the per-datasource pair-score view for readers to query.

The association edge carries each pair's integrated score; the
per-datasource partition is a relation readers query beside it. A
published relation with no reader does not compile, so this step is
the view's consumer: it reads the ``datasource_pair_score`` relation and
writes it as a tab-separated view file in the build output, ordered and
header-stated so a reader can diff it.
"""

from pathlib import PurePosixPath

from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    OutputStorage,
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.kernel import (
    ArtifactPattern,
    ArtifactType,
    DisruptedExecutionContext,
    ExecutionContext,
    Input,
    Instruction,
    InstructionKind,
    Key,
    PlanContext,
    Publication,
    Step,
    StepOutcome,
)

VIEW_KIND = InstructionKind("datasource_view", "default")

_COLUMNS = ("target_id", "disease_id", "datasource_id", "score",
            "evidence_count")


class DatasourceViewPlanner:
    """Emit the deferred step that writes the per-datasource view file."""

    component_id = "datasource_view"
    version = "1"
    runtime_fields = ()

    def plan(self, model: object, context: PlanContext) -> tuple[Step, ...]:
        del model, context
        return (
            Step(
                component=self.component_id,
                name="write.datasource_pair_score",
                inputs=(
                    Input(
                        ArtifactPattern.of(
                            "core", "data", "derived_relation",
                            "datasource_pair_score",
                        ),
                        None,
                        "scores",
                    ),
                ),
                outputs=(
                    Publication(
                        ArtifactType.of(self.component_id, "view"),
                        Key(("datasource_pair_score",)),
                    ),
                ),
                instruction=Instruction(VIEW_KIND, {
                    "relative_path": "datasource_pair_score.tsv",
                }),
                assembly_preference="deferred",
            ),
        )


class DatasourceViewExecutor:
    """Read the scored relation and write the view file it publishes."""

    kinds = (VIEW_KIND,)
    resources = (DuckDbService, OutputStorage)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        duckdb = context.resources.get(DuckDbService)
        relative_path = str(instruction_payload(instruction)["relative_path"])
        path = context.resources.get(OutputStorage).child(
            PurePosixPath(relative_path),
        )
        path.parent.mkdir(parents=True, exist_ok=True)
        columns = ", ".join(_COLUMNS)
        lines = ["\t".join(_COLUMNS)]
        for item in context.inputs.get("scores", ()):
            if item.artifact is None:
                continue
            relation = duckdb.relations.reference(item.artifact.value)
            rows = duckdb.relations.query(
                f"SELECT {columns} FROM {relation} "
                "ORDER BY target_id, disease_id, datasource_id",
            ).fetchall()
            for row in rows:
                lines.append("\t".join(str(value) for value in row))
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return succeeded(context, {"location": str(path)})


__all__ = [
    "DatasourceViewExecutor",
    "DatasourceViewPlanner",
    "VIEW_KIND",
]
