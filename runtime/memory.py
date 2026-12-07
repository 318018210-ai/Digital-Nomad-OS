"""Small, append-only project memory store (standard-library only)."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class Memory:
    def __init__(self, path: str | Path = "memory/project-memory.md") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("# Project Memory\n", encoding="utf-8")

    def remember(self, content: Any) -> None:
        """Append a timestamped entry. Dicts/lists are stored as readable JSON."""
        timestamp = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
        if isinstance(content, (dict, list)):
            rendered = json.dumps(content, ensure_ascii=False, indent=2, default=str)
        else:
            rendered = str(content)
        with self.path.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(f"\n## {timestamp}\n\n{rendered}\n")

    def recall(self) -> str:
        """Return all stored memory, or an empty string if the file was removed."""
        if not self.path.exists():
            return ""
        return self.path.read_text(encoding="utf-8")
