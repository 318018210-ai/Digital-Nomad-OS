from runtime.agent import Agent


class Router:

    def __init__(self):
        self.agent = Agent("Main Assistant")

    def dispatch(self, task):
        return self.agent.run(task)