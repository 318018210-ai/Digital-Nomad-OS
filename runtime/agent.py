"""Core agent implementation.

The current executor is intentionally a deterministic stub. Tool execution is
introduced in a later milestone; this class currently validates, records and
acknowledges tasks without claiming to perform external work.
"""
from __future__ import annotations

from typing import Any

from .memory import Memory


class Agent:
    def __init__(
        self,
        name: str = "Digital Nomad AI Agent",
        memory: Memory | None = None,
    ) -> None:
        self.name = name
        self.memory = memory or Memory()

    def run(self, task: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        if not isinstance(task, str) or not task.strip():
            raise ValueError("task must be a non-empty string")
        if context is None:
            context = {}
        if not isinstance(context, dict):
            raise ValueError("context must be a dictionary")

        result = {
            "agent": self.name,
            "task": task.strip(),
            "status": "completed",
            "result": {
                "message": "Task accepted by the core runtime; external execution is not enabled yet.",
                "context": context,
            },
        }
        self.memory.remember(result)
        return result

    def remember(self) -> str:
        return self.memory.recall()
