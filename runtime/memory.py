import os
from datetime import datetime


class Memory:

    def __init__(self, path="memory/project-memory.md"):
        self.path = path

        # 如果文件不存在，创建
        if not os.path.exists(self.path):
            os.makedirs(
                os.path.dirname(self.path),
                exist_ok=True
            )

            with open(
                self.path,
                "w",
                encoding="utf-8"
            ) as f:
                f.write("# Project Memory\n\n")


    def remember(self, content):

        time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with open(
            self.path,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(
                f"\n## {time}\n"
            )

            f.write(
                content + "\n"
            )


    def recall(self):

        with open(
            self.path,
            "r",
            encoding="utf-8"
        ) as f:

            return f.read()