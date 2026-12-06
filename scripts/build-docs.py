#!/usr/bin/env python3
# Copyright 2026 Nrupal Akolkar
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Build Apple-standard HTML documentation for Transformation Spine.

Converts docs/*.md into a static site in docs-site/ (git-ignored).
No heavyweight toolchain: markdown + jinja2 only.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

import jinja2
import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "docs-site"


def _version() -> str:
    try:
        import tomllib

        data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        return str(data["project"]["version"])
    except Exception:
        return "0.0.0"


VERSION = _version()

NAV = [
    {
        "group": "Getting Started",
        "items": [
            {"slug": "index", "title": "Overview", "src": "README"},
            {"slug": "quick-start-guide", "title": "Quick Start", "src": "quick-start-guide"},
            {"slug": "install-instructions", "title": "Installation", "src": "install-instructions"},
            {"slug": "configuration-instructions", "title": "Configuration", "src": "configuration-instructions"},
        ],
    },
    {
        "group": "Guides",
        "items": [
            {"slug": "user-guide", "title": "User Guide", "src": "user-guide"},
            {"slug": "deployment-guide", "title": "Deployment", "src": "deployment-guide"},
            {"slug": "troubleshooting-faq", "title": "Troubleshooting & FAQ", "src": "troubleshooting-faq"},
        ],
    },
    {
        "group": "Reference",
        "items": [
            {"slug": "adapters", "title": "Adapters", "src": "adapters"},
            {"slug": "connectors", "title": "Connectors", "src": "connectors"},
            {"slug": "serving", "title": "Serving / API", "src": "serving"},
            {"slug": "telemetry", "title": "Telemetry", "src": "telemetry"},
            {"slug": "workflows", "title": "Workflows", "src": "workflows"},
            {"slug": "safeguarding", "title": "Safeguarding", "src": "safeguarding"},
        ],
    },
]

FLAT = [it for g in NAV for it in g["items"]]


def render_md(text: str) -> tuple[str, list[dict[str, str]]]:
    md = markdown.Markdown(extensions=["fenced_code", "tables", "toc", "attr_list", "md_in_html"])
    html = md.convert(text)
    toc: list[dict[str, str | int]] = []
    for m in re.finditer(r'<h([23]) id="([^"]+)".*?>(.*?)</h\1>', html, re.S):
        label = re.sub("<.*?>", "", m.group(3)).strip()
        toc.append({"level": int(m.group(1)), "id": m.group(2), "label": label})

    def repl(match: re.Match[str]) -> str:
        lang = match.group(2) or "text"
        cls = f' class="language-{lang}"' if match.group(2) else ""
        return (
            f'<div class="codewrap"><div class="codehdr"><span>{lang}</span>'
            f'<button class="copybtn" onclick="copyCode(this)">Copy</button></div>'
            f"<pre><code{cls}>"
        )

    html = re.sub(r'<pre><code( class="language-([^"]+)")?>', repl, html)
    html = html.replace("</code></pre>", "</code></pre></div>")
    return html, toc  # type: ignore[return-value]


TEMPLATE = jinja2.Template(
    r"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{ title }} - Transformation Spine</title>
<style>
:root{--bg:#fff;--fg:#1d1d1f;--muted:#6e6e73;--link:#0071e3;--border:#d2d2d7;--card:#f5f5f7;--codebg:#f5f5f7;--sidebar:#fbfbfd}
[data-theme=dark]{--bg:#000;--fg:#f5f5f7;--muted:#a1a1a6;--link:#2997ff;--border:#424245;--card:#1d1d1f;--codebg:#1d1d1f;--sidebar:#111113}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;background:var(--bg);color:var(--fg);line-height:1.6}
a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
header{position:sticky;top:0;z-index:20;backdrop-filter:saturate(180%) blur(20px);background:color-mix(in srgb,var(--bg) 80%,transparent);border-bottom:1px solid var(--border);display:flex;align-items:center;gap:16px;padding:12px 24px}
.brand{font-weight:600;font-size:15px}.pill{font-size:12px;color:var(--muted);border:1px solid var(--border);padding:2px 10px;border-radius:999px}
.spacer{flex:1}.btn{background:var(--card);color:var(--fg);border:1px solid var(--border);padding:6px 12px;border-radius:8px;cursor:pointer;font-size:13px}
.layout{display:grid;grid-template-columns:260px minmax(0,1fr) 220px;min-height:calc(100vh - 52px)}
nav{border-right:1px solid var(--border);padding:20px 16px;position:sticky;top:52px;align-self:start;height:calc(100vh - 52px);overflow:auto;background:var(--sidebar)}
nav .group{font-size:11px;font-weight:600;letter-spacing:.06em;color:var(--muted);text-transform:uppercase;margin:18px 8px 8px}
nav a{display:block;padding:7px 10px;border-radius:8px;color:var(--fg);font-size:14px}
nav a.active{background:var(--card);color:var(--link);font-weight:500}
main{padding:32px 40px;max-width:980px}.crumbs{font-size:13px;color:var(--muted);margin-bottom:8px}
h1{font-size:34px;letter-spacing:-.01em;line-height:1.15;margin:8px 0 16px} h2{font-size:24px;margin:32px 0 10px;scroll-margin-top:72px} h3{font-size:18px;margin:24px 0 8px;scroll-margin-top:72px}
p,li{font-size:15px} code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.9em;background:var(--codebg);padding:2px 6px;border-radius:6px}
.codewrap{margin:16px 0;border:1px solid #333;border-radius:12px;overflow:hidden;background:#1d1d1f}
.codehdr{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;background:#2d2d2f;color:#a1a1a6;font-size:12px}
.copybtn{background:#3a3a3c;color:#f5f5f7;border:none;padding:4px 10px;border-radius:6px;cursor:pointer;font-size:12px}
pre{margin:0;padding:16px;overflow:auto} pre code{background:transparent;color:#f5f5f7;padding:0}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:14px;display:block;overflow:auto} th,td{border-bottom:1px solid var(--border);padding:10px 12px;text-align:left;vertical-align:top} th{font-weight:600}
.toc{padding:24px 16px;position:sticky;top:52px;align-self:start;height:calc(100vh - 52px);overflow:auto;border-left:1px solid var(--border)}
.toc h4{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin:0 0 10px}
.toc a{display:block;font-size:13px;color:var(--muted);padding:4px 0}.toc a.l3{padding-left:12px}
.pager{display:flex;justify-content:space-between;gap:16px;margin-top:40px;padding-top:20px;border-top:1px solid var(--border)}
footer{padding:24px 40px;color:var(--muted);font-size:13px;border-top:1px solid var(--border)}
@media(max-width:1100px){.layout{grid-template-columns:260px minmax(0,1fr)}.toc{display:none}}
@media(max-width:800px){.layout{grid-template-columns:1fr}nav{position:static;height:auto;border-right:none;border-bottom:1px solid var(--border)}main{padding:20px}}
</style>
</head>
<body>
<header>
  <span class="brand">Transformation Spine</span>
  <span class="pill">v{{ version }}</span>
  <span class="spacer"></span>
  <input id="q" class="btn" placeholder="Filter pages..." oninput="filterNav(this.value)" style="width:180px">
  <button class="btn" onclick="toggleTheme()" id="themebtn">Dark</button>
</header>
<div class="layout">
<nav id="sidenav">
{% for g in nav %}
  <div class="group">{{ g.group }}</div>
  {% for it in g["items"] %}
    <a href="{{ it.slug }}.html" data-title="{{ it.title|lower }}" class="{{ 'active' if it.slug==slug else '' }}">{{ it.title }}</a>
  {% endfor %}
{% endfor %}
</nav>
<main>
  <div class="crumbs"><a href="index.html">Docs</a> / {{ title }}</div>
  <article>{{ body }}</article>
  <div class="pager">
    <div>{% if prev %}<a href="{{ prev.slug }}.html">&lt;- {{ prev.title }}</a>{% endif %}</div>
    <div>{% if nxt %}<a href="{{ nxt.slug }}.html">{{ nxt.title }} -&gt;</a>{% endif %}</div>
  </div>
</main>
<aside class="toc"><h4>On this page</h4>{% for t in toc %}<a class="l{{t.level}}" href="#{{t.id}}">{{t.label}}</a>{% endfor %}</aside>
</div>
<footer>Transformation Spine v{{ version }} - Built {{ built }} - <a href="https://github.com/nrupala/TransformationSpine">GitHub</a></footer>
<script>
function toggleTheme(){const h=document.documentElement;const n=h.dataset.theme==='dark'?'light':'dark';h.dataset.theme=n;localStorage.setItem('ts-theme',n);document.getElementById('themebtn').textContent=n==='dark'?'Light':'Dark';}
(function(){const s=localStorage.getItem('ts-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');document.documentElement.dataset.theme=s;document.addEventListener('DOMContentLoaded',()=>{const b=document.getElementById('themebtn'); if(b) b.textContent=s==='dark'?'Light':'Dark';});})();
function copyCode(btn){const code=btn.closest('.codewrap').querySelector('code').innerText;navigator.clipboard.writeText(code);btn.textContent='Copied';setTimeout(()=>btn.textContent='Copy',1200);}
function filterNav(q){q=q.toLowerCase();document.querySelectorAll('#sidenav a[data-title]').forEach(a=>{a.style.display=a.dataset.title.includes(q)?'block':'none';});}
</script>
</body></html>"""
)


def source_for(slug: str, src: str) -> str:
    p = ROOT / "README.md" if slug == "index" else DOCS / f"{src}.md"
    if p.exists():
        return p.read_text(encoding="utf-8")
    return f"# {slug}\n\n(Documentation pending.)\n"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    built = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    pages = []
    for i, item in enumerate(FLAT):
        text = source_for(item["slug"], item["src"])
        body, toc = render_md(text)
        prev = FLAT[i - 1] if i > 0 else None
        nxt = FLAT[i + 1] if i + 1 < len(FLAT) else None
        html = TEMPLATE.render(
            title=item["title"],
            slug=item["slug"],
            body=body,
            toc=toc,
            nav=NAV,
            prev=prev,
            nxt=nxt,
            version=VERSION,
            built=built,
        )
        (OUT / f"{item['slug']}.html").write_text(html, encoding="utf-8")
        pages.append(item["slug"])
        print(f"  built {item['slug']}.html")
    manifest = {"version": VERSION, "built": built, "pages": pages}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"docs OK: {len(pages)} pages -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
