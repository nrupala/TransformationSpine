<!-- Copyright 2026 Nrupal Akolkar -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Repository Structure

Actual layout (source of truth is the tree; this file summarizes it).

```
TransformationSpine/
├── .github/workflows/ci.yml      # CI: ruff, ruff format, mypy, pytest (3.11/3.12)
├── ASFQC/
│   ├── GATES.md                  # ASF gate tracker (append-only evidence)
│   └── README.md
├── docs/                         # Markdown docs (user + reference)
│   ├── user-guide.md
│   ├── quick-start-guide.md
│   ├── install-instructions.md
│   ├── configuration-instructions.md
│   ├── deployment-guide.md
│   ├── troubleshooting-faq.md
│   ├── adapters.md  connectors.md  serving.md  telemetry.md  workflows.md  ...
├── docs-site/                    # Built HTML docs (generated; git-ignored)
├── ledger/                       # Runtime CTST ledger output (git-ignored, .gitkeep tracked)
├── scripts/
│   ├── build-docs.py             # Builds Apple-standard HTML docs -> docs-site/
│   ├── verify-docs.py            # Verifies required pages exist
│   ├── certify.py
│   └── safeguard.sh
├── skills/                       # Agent skill definitions
├── src/spine/                    # Package source
│   ├── __init__.py  api.py  cli wiring support
│   ├── adapters.py  connectors.py  provider.py  factory.py
│   ├── context.py  store.py  ctst.py  result.py
│   ├── workflow/  agents/  safeguard.py  oplog.py  telemetry
├── tests/                        # pytest suite (offline)
├── spine_cli.py                  # CLI entrypoint
├── Providers.yaml  Routing.yaml  tools.yaml
├── User_Profile.example.yaml     # personal User_Profile.yaml is git-ignored
├── pyproject.toml  README.md  CHANGELOG.md  LICENSE  NOTICE
└── AGENT_CONTRACT.md  Decisions.md  BUILD_PLAN.md  DEVELOPMENT_PROGRESS_TRACKER.md
```

Notes:
- `ledger/` and `logs/` hold runtime output and are git-ignored (kept out of GitHub).
- `User_Profile.yaml`, secrets (`.env*`, keys), and model weights/caches are git-ignored.
