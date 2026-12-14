"""A generic row-operation router for the engine's row-source registry.

The engine's registry holds one emitter per node type; several relation
operations share the row-operation node type. This router is the single
registered emitter: it dispatches by the plan's operation to the emitter that
owns it. Adding a relation operation adds an emitter class and one route here —
never a branch in the router itself.
"""

from collections.abc import Mapping
from typing import Any

from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class RowOperationRouter:
    """Dispatch row-operation emission by the plan's operation."""

    node_type = RowOperationDTO

    def __init__(self, routes: Mapping[str, Any]) -> None:
        self._routes: dict[str, Any] = dict(routes)

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        emitter = self._routes.get(plan.operation)
        if emitter is None:
            raise ValueError(
                f"no row-source emitter is routed to operation "
                f"{plan.operation!r}; compose one into the router"
            )
        return emitter.emit(plan, context)


__all__ = ["RowOperationRouter"]