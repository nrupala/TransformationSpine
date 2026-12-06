# Quick Start Guide

Get Transformation Spine running locally in about 5 minutes.

## Prerequisites

- Python **3.11+** (3.12 also supported)
- A local OpenAI-compatible model endpoint (optional, for live transforms). The default profile expects llama.cpp at `http://127.0.0.1:8830` with model `Qwen3.5-9B-Q8_0`.

## 1. Install

```bash
git clone https://github.com/nrupala/TransformationSpine.git
cd TransformationSpine
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Verify:

```bash
python -m pytest tests -q
python -m ruff check src tests spine_cli.py
python -m mypy src
```

Expected: tests pass, ruff clean, mypy clean.

## 2. Check status (no server required)

```bash
python spine_cli.py --no-server status
python spine_cli.py --no-server context
python spine_cli.py --no-server provider list
```

## 3. Start the API

```bash
python spine_cli.py serve --host 127.0.0.1 --port 8000
```

Then in another terminal:

```bash
curl -s http://127.0.0.1:8000/api/v1/status
```

## 4. Run a transform (local profile)

With a local llama.cpp server running on the default endpoint:

```bash
python spine_cli.py --profile local transform "Summarize the goal of this repository"
```

Or call the API directly:

```bash
curl -s -X POST http://127.0.0.1:8000/api/v1/transform \
  -H "Content-Type: application/json" \
  -d '{"intent":"Summarize the goal of this repository","provider":"llama.cpp","scope":"session"}'
```

## 5. Use MCP (stdio)

```bash
python spine_cli.py mcp
```

This serves the spine over MCP on stdio for agent clients.

## Next steps

- Read the [User Guide](user-guide.md) for workflows and concepts.
- See [Configuration](configuration-instructions.md) for profiles, env vars, and routing.
- See [Deployment](deployment-guide.md) for running as a service.
