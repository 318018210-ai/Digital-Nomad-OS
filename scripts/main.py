"""Command-line entry point for Digital Nomad OS."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

# Support both python scripts/main.py and python -m scripts.main.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.router import Router  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a Digital Nomad OS task.")
    parser.add_argument("--agent", default="core", help="Agent name (default: core)")
    parser.add_argument("--task", default="Build Digital Nomad AI system", help="Task to dispatch")
    parser.add_argument(
        "--context",
        default='{"source":"cli"}',
        help="Context as a JSON object (default: %(default)s)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        context: Any = json.loads(args.context)
    except json.JSONDecodeError as exc:
        print(f"Invalid --context JSON: {exc}", file=sys.stderr)
        return 2
    if not isinstance(context, dict):
        print("--context must decode to a JSON object", file=sys.stderr)
        return 2

    result = Router().dispatch(
        {"agent": args.agent, "task": args.task, "context": context}
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
