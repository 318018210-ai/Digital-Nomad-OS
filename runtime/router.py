from .agent import Agent


class Router:

    def __init__(self):

        self.agents = {
            "core": Agent(
                "Nomad Core Agent"
            )
        }


    def dispatch(self, request):

        if isinstance(request, str):
            request = {"task": request}

        if not isinstance(request, dict):
            return {
                "agent": "router",
                "task": None,
                "status": "error",
                "result": "Request must be a dict or string"
            }

        agent_name = request.get("agent", "core")
        task = request.get("task")
        context = request.get("context", {})

        if not task:
            return {
                "agent": agent_name,
                "task": task,
                "status": "error",
                "result": "Task is required"
            }

        agent = self.agents.get(agent_name)

        if agent is None:
            return {
                "agent": agent_name,
                "task": task,
                "status": "error",
                "result": f"Agent {agent_name} not found"
            }

        return agent.run(task, context)