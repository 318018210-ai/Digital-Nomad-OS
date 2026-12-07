"""Request validation and dispatch for Digital Nomad OS."""
from __future__ import annotations

from typing import Any

from .agent import Agent


class Router:
    def __init__(self, agents: dict[str, Agent] | None = None) -> None:
        self.agents = agents if agents is not None else {"core": Agent("Nomad Core Agent")}

    @staticmethod
    def _error(agent: Any, task: Any, message: str) -> dict[str, Any]:
        return {
            "agent": agent if isinstance(agent, str) else "router",
            "task": task,
            "status": "error",
            "result": message,
        }

    def dispatch(self, request: str | dict[str, Any]) -> dict[str, Any]:
        if isinstance(request, str):
            request = {"task": request}
        if not isinstance(request, dict):
            return self._error("router", None, "Request must be a dictionary or string")

        agent_name = request.get("agent", "core")
        task = request.get("task")
        context = request.get("context", {})

        if not isinstance(agent_name, str) or not agent_name.strip():
            return self._error("router", task, "agent must be a non-empty string")
        if not isinstance(task, str) or not task.strip():
            return self._error(agent_name, task, "task must be a non-empty string")
        if not isinstance(context, dict):
            return self._error(agent_name, task, "context must be a dictionary")

        agent = self.agents.get(agent_name)
        if agent is None:
            return self._error(agent_name, task, f"Agent '{agent_name}' not found")

        try:
            return agent.run(task, context)
        except (TypeError, ValueError) as exc:
            return self._error(agent_name, task, str(exc))
