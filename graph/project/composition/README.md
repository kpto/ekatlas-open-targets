# Composition

**BLUF:** One fragment per family; the manifest aggregates them. Parallel
authors never share an edit surface.

## The fragment protocol

A fragment is a plain module (e.g. `evidence_streams.py`) exporting up to five
values. The manifest imports every fragment named in its `FAMILIES` tuple and
composes the union:

| Value | Type | Composed into |
|---|---|---|
| `OPERATIONS` | `tuple[OperationSpec, ...]` | `ExpressionsLanguage((*DEFAULT_OPERATIONS, ...))` |
| `OPERATOR_EMITTERS` | `tuple` | `DuckDbInstructionEmitter().with_operators(...)` |
| `ROW_SOURCE_ROUTES` | `Mapping[str, emitter]` | `RowOperationRouter(...)` — keyed by operation name |
| `PLANNERS` | `tuple[Planner, ...]` | `default_toolchain(planners=...)` |
| `EXECUTORS` | `tuple[StepExecutor, ...]` | `default_toolchain(executors=...)` |

Missing values may be omitted or empty. A fragment owns nothing beyond its
parts: no declarations, no blueprint, no workflow.

## Rules

- Adding a family = adding a fragment module + one name in the manifest's
  `FAMILIES` tuple. Never edit inside another family's fragment, and never edit
  the manifest beyond the tuple.
- Row operations are routed by **operation name** through the shared
  `RowOperationRouter` — the router dispatches by `plan.operation`; adding an
  operation adds an emitter and one route, never a branch.
- Instantiation happens at fragment import (module level); the manifest only
  aggregates. Importing the manifest builds nothing.
- The meta-graph catalogue target stays in the manifest (it is the graph's
  publication, not a family's part). A family's own output target belongs to
  that family's fragment — and only when its slice's purpose names the consumer.

## Current fragments

- `foundations.py` — the pinned-snapshot decode layer: the curie value
  operation; the Ensembl dump, OBO Graph JSON and JSON document-array adapters.
- `disease.py` — disease-namespace resolution: label-collision and
  cross-reference row operations.
- `association.py` — association scoring: the score-mapping value operations
  and the pair-aggregation row operation.