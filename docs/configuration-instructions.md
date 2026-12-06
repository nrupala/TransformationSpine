# Configuration Instructions

Transformation Spine is configured by environment variables and YAML files. Defaults are safe for local development.

## Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `SPINE_PROFILE` | `local` | Active provider/routing profile (`local`, `cloud`, `hybrid`). |
| `SPINE_CONTEXT_PATH` | `spine-context.json` | Path to the persisted context store. |
| `SPINE_TOOLS_PATH` | `./tools.yaml` | Path to the tool registry YAML. |
| `SPINE_LLAMA_ENDPOINT` | `http://127.0.0.1:8830` | Default llama.cpp OpenAI-compatible endpoint (local profile). |
| `SPINE_LLAMA_MODEL` | `Qwen3.5-9B-Q8_0` | Default local model name. |
| `OPENAI_API_KEY` | (unset) | API key for OpenAI-compatible cloud providers. |
| `ANTHROPIC_API_KEY` | (unset) | API key for Anthropic provider. |
| `HF_API_KEY` | (unset) | API key for HuggingFace Inference API. |

Notes:
- Never commit secrets. `.env`/`*.key`/`*.pem`/`secrets/` are git-ignored.
- Personal profile `User_Profile.yaml` is git-ignored; commit only `User_Profile.example.yaml`.

## Profiles (local / cloud / hybrid)

Select a profile via CLI or env:

```bash
python spine_cli.py --profile local status
# or
$env:SPINE_PROFILE = "cloud"   # PowerShell
export SPINE_PROFILE=cloud      # bash
```

## Providers.yaml

`Providers.yaml` declares named providers per profile. Example (shipped in repo):

```yaml
providers:
  local:
    endpoint: http://127.0.0.1:8830/v1
    models: [Qwen3.5-9B-Q8_0]
  cloud:
    openai:
      endpoint: https://api.openai.com/v1
      models: [gpt-5]
```

The CLI and API load this to build provider maps. A missing/unreadable file falls back to built-in defaults.

## Routing.yaml

`Routing.yaml` maps task types to primary/fallback providers per profile:

```yaml
routes:
  local:
    coding:
      primary: { provider: local, model: Qwen3.5-9B-Q8_0 }
  cloud:
    coding:
      primary: { provider: anthropic, model: sonnet }
      fallback: { provider: openai, model: gpt-5 }
```

## tools.yaml

`tools.yaml` registers tools available to the spine (filesystem, etc.). Override location with `SPINE_TOOLS_PATH`. Missing file means no registered tools (safe default).

## Context & ledger

- Context facts are stored at `SPINE_CONTEXT_PATH` (default `spine-context.json`).
- The CTST ledger is append-only JSONL under `ledger/` (git-ignored runtime output). The `ledger/` directory is kept in git via `.gitkeep`.

## Verify configuration

```bash
python spine_cli.py --no-server status
python spine_cli.py --no-server provider list
python spine_cli.py --profile local --no-server status
```

See [Deployment Guide](deployment-guide.md) for service-mode configuration.
