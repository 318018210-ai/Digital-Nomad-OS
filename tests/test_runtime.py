from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from runtime.agent import Agent
from runtime.memory import Memory
from runtime.router import Router


class MemoryTests(unittest.TestCase):
    def test_creates_parent_and_appends_structured_entries(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "nested" / "memory.md"
            memory = Memory(path)
            memory.remember({"hello": "世界", "count": 2})
            contents = memory.recall()
            self.assertIn("# Project Memory", contents)
            self.assertIn('"hello": "世界"', contents)
            self.assertIn('"count": 2', contents)

    def test_recall_returns_empty_if_file_was_removed(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "memory.md"
            memory = Memory(path)
            path.unlink()
            self.assertEqual(memory.recall(), "")


class AgentTests(unittest.TestCase):
    def test_run_returns_stable_result_and_persists_it(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            memory = Memory(Path(temp_dir) / "memory.md")
            result = Agent("Test Agent", memory).run("  ship feature  ", {"source": "test"})
            self.assertEqual(result["task"], "ship feature")
            self.assertEqual(result["status"], "completed")
            self.assertIn("ship feature", memory.recall())

    def test_rejects_invalid_task_and_context(self) -> None:
        agent = Agent(memory=Memory(Path(tempfile.gettempdir()) / "dn-os-agent-test.md"))
        with self.assertRaises(ValueError):
            agent.run(" ")
        with self.assertRaises(ValueError):
            agent.run("valid", ["not", "a", "dict"])  # type: ignore[arg-type]


class RouterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        memory = Memory(Path(self.temp_dir.name) / "memory.md")
        self.router = Router({"core": Agent("Nomad Core Agent", memory)})

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_dispatches_string_and_dictionary_requests(self) -> None:
        string_result = self.router.dispatch("hello")
        dict_result = self.router.dispatch(
            {"agent": "core", "task": "build", "context": {"source": "test"}}
        )
        self.assertEqual(string_result["status"], "completed")
        self.assertEqual(dict_result["agent"], "Nomad Core Agent")
        self.assertEqual(dict_result["result"]["context"], {"source": "test"})

    def test_returns_clear_errors_for_invalid_requests(self) -> None:
        cases = [
            (None, "Request must be a dictionary or string"),
            ({}, "task must be a non-empty string"),
            ({"task": "x", "context": []}, "context must be a dictionary"),
            ({"agent": "missing", "task": "x"}, "Agent 'missing' not found"),
        ]
        for request, expected in cases:
            with self.subTest(request=request):
                result = self.router.dispatch(request)  # type: ignore[arg-type]
                self.assertEqual(result["status"], "error")
                self.assertIn(expected, result["result"])


if __name__ == "__main__":
    unittest.main()
