# Deployment Guide

This guide covers running Transformation Spine as a local service or on a host.

## Runtime modes

| Mode | Command | Use |
|---|---|---|
| CLI (no server) | `python spine_cli.py --no-server status` | Local inspection, scripting |
| API server | `python spine_cli.py serve --host 127.0.0.1 --port 8000` | HTTP API for tools/agents |
| MCP stdio | `python spine_cli.py mcp` | Agent integration over MCP (stdio) |
| Module | `python -m uvicorn spine.api:app --host 127.0.0.1 --port 8000` | Direct ASGI serving |

## Local deployment (single machine)

1. Install (see [Install Instructions](install-instructions.md)).
2. Configure profile/env (see [Configuration](configuration-instructions.md)).
3. Start:

```bash
python spine_cli.py serve --host 127.0.0.1 --port 8000
```

4. Health check:

```bash
curl -s http://127.0.0.1:8000/api/v1/status
```

## Production notes

- **Bind address**: keep `127.0.0.1` unless you intentionally expose the service; front with a reverse proxy (nginx/caddy) if exposed.
- **TLS/auth**: terminate TLS at the reverse proxy; add authn/authz before exposing beyond localhost.
- **Process supervision**: run under systemd / a Windows service / a supervisor. Example (systemd):

```ini
[Unit]
Description=Transformation Spine
After=network.target

[Service]
Type=simple
WorkingDirectory=/opt/TransformationSpine
ExecStart=/opt/TransformationSpine/.venv/bin/python spine_cli.py serve --host 127.0.0.1 --port 8000
Restart=on-failure
Environment=SPINE_PROFILE=local

[Install]
WantedBy=multi-user.target
```

- **State**: context persists to `SPINE_CONTEXT_PATH`; ledger writes to `ledger/`. Back up these paths if you need durability.
- **Logs**: operational logs go to `logs/` (git-ignored). See [Troubleshooting & FAQ](troubleshooting-faq.md).

## Docker

No Docker runtime is required or provided by this project (per project policy). Use a virtualenv or system package deployment.

## Rollback

Deployments are file-based. Roll back by checking out the previous git tag and restarting the service:

```bash
git checkout v0.3.1
python -m pip install -e .
# restart service
```
