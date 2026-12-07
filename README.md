# Digital Nomad OS

**Learn Faster. Build Faster. Ship Faster.**

Digital Nomad OS is a modular personal AI workbench for digital creators and digital nomads. Its intended workflow is:

**Search → Learn → Build → Automate → Ship**

This repository is under active development. The current P0 milestone hardens the Python runtime foundation; it does not yet provide autonomous browsing, external tool execution, or a production agent platform.

## Current status

- Core runtime: request validation, agent dispatch, and append-only project memory.
- CLI: run a task from the command line with optional agent and JSON context.
- Prompt Lab: maintained separately on the feature/prompt-lab-v1 branch; it is not merged into this branch.
- External execution: planned, not implemented in the current runtime.

## Requirements

- Python 3.10 or newer
- No third-party Python dependencies for the P0 runtime

## Quick start

From the repository root:

```bash
python scripts/main.py
```

Or pass a task and context:

```bash
python scripts/main.py --agent core --task "Research a product opportunity" --context '{"source":"cli","market":"US"}'
```

The CLI prints a JSON result. Successful task dispatches are appended to `memory/project-memory.md`. The current core agent is a deterministic stub: it validates and records the request but does not actually research the web or call external services.

## Run tests

```bash
python -m unittest discover -s tests -v
```

No network access or API key is required for the unit tests.

## Project structure

```text
runtime/
  agent.py       Core agent contract
  memory.py      Append-only project memory
  router.py      Request validation and agent dispatch
scripts/
  main.py        CLI entry point
tests/
  test_runtime.py
memory/
  project-memory.md  Created automatically on first run
modules/
  prompt-lab/    Independent Prompt Lab module (on its feature branch)
```

## Configuration and secrets

P0 has no external API credentials. When integrations are added, keep credentials in environment variables or a local untracked `.env` file. Never commit API keys, tokens, cookies, or personal data. A safe example configuration should use placeholders only.

## Roadmap

- [x] P0 foundation: stable runtime contracts, path-safe memory, CLI validation, unit tests
- [ ] P1 execution adapters: Box/browser workflows with explicit permissions and execution logs
- [ ] P2 Prompt Lab V1.1/V2: standard brief import, model connections, comparisons, scoring, history, and cost tracking
- [ ] P3 workflow dashboard: task progress, approvals, and mobile-friendly review

## Development principles

1. Keep the core runtime dependency-light and testable.
2. Make external actions explicit, observable, and permission-aware.
3. Separate agent planning from tool execution.
4. Record what happened; never report a task as externally completed unless the work was actually performed.
