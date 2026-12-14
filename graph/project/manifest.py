"""The project's composition: its blueprint and workflow.

The values are declarations. `ekatlas blueprint`, `ekatlas workflow` and `ekatlas run` read
them and perform the requested step; importing this module builds nothing.

The manifest aggregates the composition fragments — one per family, each owning
its own parts (see composition/README.md) — and composes the languages, engine
and toolchain from their union. A family is added by naming its fragment here,
never by editing inside another family's files. The meta-graph catalogue target
is the graph's published catalogue: the root purpose names researchers exploring
the platform. The graph publishes no jsonl dump; when a slice's purpose names a
consumer, that consumer's target is added to the fragment that owns it.
"""

from pathlib import Path

from ekatlas import (
    DEFAULT_OPERATIONS,
    Blueprint,
    Workflow,
    default_languages,
    default_toolchain,
)
from ekatlas.api import DEFAULT_EXECUTORS
from ekatlas.distribution import (
    DuckDbInstructionEmitter,
    DuckDbSqlEmitter,
    ExpressionsLanguage,
    MetaGraphPlanner,
)

from project.composition import (
    association,
    association_depth,
    baseline_expression,
    chembl,
    clinical_family,
    credible_sets,
    crispr_screens,
    disease,
    drug_family,
    entities,
    evidence_adapters,
    evidence_rest,
    foundations,
    go_enhancer,
    interactions,
    model_views,
    remainder,
    target_annotations,
    variant_annotations,
)
from project.modules.row_operation_router import RowOperationRouter

ROOT = Path(__file__).parent

FAMILIES = (
    foundations,
    disease,
    association,
    association_depth,
    baseline_expression,
    chembl,
    clinical_family,
    credible_sets,
    crispr_screens,
    drug_family,
    entities,
    evidence_adapters,
    evidence_rest,
    go_enhancer,
    interactions,
    model_views,
    remainder,
    target_annotations,
    variant_annotations,
)

expressions = ExpressionsLanguage((
    *DEFAULT_OPERATIONS,
    *(operation for family in FAMILIES for operation in family.OPERATIONS),
))
languages = default_languages(expressions=expressions)

blueprint = Blueprint(namespace_path=ROOT, languages=languages)

engine = DuckDbSqlEmitter(
    instruction_emitter=DuckDbInstructionEmitter()
    .with_operators(
        *(emitter for family in FAMILIES for emitter in family.OPERATOR_EMITTERS),
    )
    .with_row_sources(
        RowOperationRouter({
            name: emitter
            for family in FAMILIES
            for name, emitter in family.ROW_SOURCE_ROUTES.items()
        }),
    ),
)

toolchain = default_toolchain(
    languages=languages,
    planners=(
        *(planner for family in FAMILIES for planner in family.PLANNERS),
        MetaGraphPlanner(),
    ),
    executors=(
        *(executor for family in FAMILIES for executor in family.EXECUTORS),
        *DEFAULT_EXECUTORS,
    ),
    engine=engine,
)

workflow = Workflow(
    blueprint=blueprint,
    toolchain=toolchain,
    output_directory=ROOT.parent / "build",
)