from .memory import Memory


class Agent:

    def __init__(
        self,
        name="Digital Nomad AI Agent"
    ):
        self.name = name

        # 连接永久记忆系统
        self.memory = Memory()


    def run(self, task, context=None):

        context = context or {}

        result = {
            "agent": self.name,
            "task": task,
            "status": "completed",
            "result": {
                "task": task,
                "context": context,
                "message": "Task processed"
            }
        }


        # 写入永久记忆
        self.memory.remember(
            str(result)
        )


        return result


    def remember(self):

        return self.memory.recall()