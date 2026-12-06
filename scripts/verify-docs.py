# Copyright 2026 Nrupal Akolkar
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Verify docs-site build output (G9 evidence)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs-site"

REQUIRED = {
    "index",
    "quick-start-guide",
    "install-instructions",
    "configuration-instructions",
    "user-guide",
    "deployment-guide",
    "troubleshooting-faq",
}

manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
pages = set(manifest["pages"])
missing = REQUIRED - pages
assert not missing, f"missing required pages: {sorted(missing)}"
for slug in REQUIRED:
    p = OUT / f"{slug}.html"
    assert p.exists(), f"missing file: {p}"
    size = p.stat().st_size
    assert size > 1000, f"stub/too-small page: {p} ({size} bytes)"
print(f"docs verify OK: {len(pages)} pages present, required set satisfied (built {manifest.get('built')})")
