# Installation Instructions

## Supported platforms

- Linux, macOS, Windows (Windows Subsystem for Linux recommended for POSIX sandboxing features)
- Python 3.11 or 3.12

## Prerequisites

- Python >= 3.11 (`python --version`)
- `pip` (bundled with Python)
- Git (to clone the repository)
- Optional (for live local inference): a running llama.cpp server exposing an OpenAI-compatible `/v1` endpoint (default `http://127.0.0.1:8830`)

## Install from source (recommended)

```bash
git clone https://github.com/nrupala/TransformationSpine.git
cd TransformationSpine
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

This installs the package in editable mode plus dev tools (pytest, ruff, mypy).

### Optional extras

- Local HuggingFace/embedding stack (heavy; install only when needed):

```bash
python -m pip install -e ".[dev,local]"
```

## Verify the installation

Run the full quality gate:

```bash
python -m pytest tests -q
python -m ruff check src tests spine_cli.py
python -m ruff format --check src tests spine_cli.py
python -m mypy src
```

All commands must exit 0. The test suite runs offline (no live model required).

## Minimal runtime install (no dev tools)

```bash
python -m pip install -e .
```

Runtime dependencies (declared in `pyproject.toml`): `pydantic`, `fastapi`, `httpx`, `uvicorn`, `pyyaml`.

## Configuration

Copy the example profile and adjust:

```bash
cp User_Profile.example.yaml User_Profile.yaml
```

`User_Profile.yaml` is git-ignored (personal/local). See [Configuration Instructions](configuration-instructions.md).

## Troubleshooting install

- **`ModuleNotFoundError` for fastapi/httpx/uvicorn/pyyaml**: run `python -m pip install -e ".[dev]"` again (core deps are declared in `pyproject.toml`).
- **mypy/ruff not found**: ensure you installed the `[dev]` extra.
- **Python version too old**: use Python 3.11+.
- See [Troubleshooting & FAQ](troubleshooting-faq.md) for runtime issues.
