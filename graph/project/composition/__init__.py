"""Composition fragments.

The manifest aggregates one fragment per family; each family owns its own
fragment file, so parallel authors never share an edit surface. A fragment is a
plain module exporting up to five values — the manifest imports them and composes
the languages, engine and toolchain from the union:

    OPERATIONS: tuple          # OperationSpecs for the expressions language
    OPERATOR_EMITTERS: tuple   # value-operation emitters for the engine
    ROW_SOURCE_ROUTES: dict    # operation name -> row-source emitter (the
                               # RowOperationRouter dispatches by plan.operation)
    PLANNERS: tuple            # step planners (adapters, passes, targets)
    EXECUTORS: tuple           # step executors

A fragment owns nothing beyond its parts: no declarations, no blueprint, no
workflow. Adding a family adds a fragment module and one name to the manifest's
FAMILIES tuple — never an edit inside another family's file.
"""