# User Guide

This guide explains how to use Transformation Spine day to day.

## Concepts

- **Context** is scoped and owned by the spine (not the model). Scopes: `TRANSIENT` (one call), `SESSION` (one task), `PROJECT` (project lifecycle), `PERSISTENT` (forever).
- **Providers** are pluggable model backends (llama.cpp, OpenAI-compatible, Anthropic, HuggingFace, Ollama). The spine routes by profile/task.
- **Outcome convergence**: a transform produces a result with an error signal; the spine iterates until the gap is closed, regardless of which model ran.
- **CTST ledger**: an append-only, hash-chained JSONL record of context-tracked state transitions.

## CLI

Run `python spine_cli.py --help`. Key commands:

```bash
# status / context / telemetry
python spine_cli.py --no-server status
python spine_cli.py --no-server context
python spine_cli.py --no-server telemetry

# list providers (per profile)
python spine_cli.py --profile local --no-server provider list

# transform
python spine_cli.py --profile local transform "Your intent here"

# serve the HTTP API
python spine_cli.py serve --host 127.0.0.1 --port 8000

# serve MCP (stdio) for agent clients
python spine_cli.py mcp

# ledger
python spine_cli.py --no-server ledger

# workflow
python spine_cli.py --no-server workflow
```

`--no-server` runs commands without starting the API server.

## HTTP API

Start the server (`python spine_cli.py serve`), then:

- `GET /api/v1/status` — spine status
- `POST /api/v1/transform` — run a transform
  ```json
  {"intent":"...", "provider":"llama.cpp", "scope":"session"}
  ```
- Context/ledger/telemetry endpoints are exposed by the API (see `src/spine/api.py`).

Example:

```bash
curl -s http://127.0.0.1:8000/api/v1/status
curl -s -X POST http://127.0.0.1:8000/api/v1/transform \
  -H "Content-Type: application/json" \
  -d '{"intent":"Write a haiku about convergence","provider":"llama.cpp","scope":"session"}'
```

## MCP

`python spine_cli.py mcp` serves the spine as an MCP server over stdio, so MCP-capable agents can call spine tools.

## Profiles and routing

Profiles (`local`, `cloud`, `hybrid`) select which providers/models are used. Configure in `Providers.yaml` / `Routing.yaml` and select with `--profile` or `SPINE_PROFILE`. See [Configuration](configuration-instructions.md).

## Safety & governance

- File access is confined to the project root; path escapes are rejected.
- Destructive shell commands are blocked by the safeguard layer.
- Prefer local-first operation; cloud providers require explicit keys.
- Decisions are recorded in `Decisions.md`; gate evidence in `ASFQC/GATES.md`.

## Troubleshooting

See [Troubleshooting & FAQ](troubleshooting-faq.md).
