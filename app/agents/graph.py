"""
LangGraph-ready agent graph primitives.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from uuid import uuid4

GraphNode = Callable[[dict[str, object]], Awaitable[dict[str, object]]]


@dataclass
class AgentGraph:
    """
    Sequential graph runner used as a stable LangGraph boundary.
    """

    nodes: list[GraphNode] = field(default_factory=list)
    checkpoints: dict[str, dict[str, object]] = field(default_factory=dict)

    def add_node(
        self,
        node: GraphNode,
    ) -> None:
        """
        Append a node to the graph.
        """

        self.nodes.append(node)

    async def run(
        self,
        state: dict[str, object],
    ) -> dict[str, object]:
        """
        Execute graph nodes sequentially.
        """

        current = dict(state)

        for node in self.nodes:
            current.update(await node(current))

        checkpoint_id = str(uuid4())
        current["checkpoint_id"] = checkpoint_id
        self.checkpoints[checkpoint_id] = dict(current)

        return current

    def get_checkpoint(
        self,
        checkpoint_id: str,
    ) -> dict[str, object] | None:
        """
        Retrieve a saved graph checkpoint.
        """

        checkpoint = self.checkpoints.get(checkpoint_id)

        if checkpoint is None:
            return None

        return dict(checkpoint)
