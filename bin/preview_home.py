"""Render an offline homepage and publication index from this site's templates and bibliography."""
from pathlib import Path
from html import escape
import re
import shutil

root = Path(__file__).resolve().parents[1]
out = root / "_site"
out.mkdir(exist_ok=True)
home = (root / "_layouts/faculty-home.html").read_text(encoding="utf-8")
card = (root / "_layouts/home-paper.html").read_text(encoding="utf-8")
bib = (root / "_bibliography/papers.bib").read_text(encoding="utf-8")
entries = []
for block in re.split(r"(?m)^@\w+\{", bib)[1:]:
    fields = dict(re.findall(r"(?m)^\s*(\w+)\s*=\s*\{(.*?)\},?\s*$", block))
    entries.append(fields)

def asset(path):
    target = out / path
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(root / path, target)
    return path

def render_card(e):
    html = card
    html = re.sub(r"{% if entry\.(\w+) %}(.*?){% endif %}", lambda m: m[2] if e.get(m[1]) else "", html)
    if e.get("preview"):
        img = asset("assets/img/publication_preview/" + e["preview"])
        html = re.sub(r"\{\{ entry.preview .*? \}\}", escape(img), html)
    html = html.replace("{{ entry.journal | default: entry.booktitle }}", escape(e.get("journal") or e["booktitle"]))
    html = html.replace("{{ reference }}", escape(e.get("author", "").replace(" and ", " · ")))
    return re.sub(r"\{\{ entry\.(\w+)(?: \| escape)? \}\}", lambda m: escape(e[m[1]]), html)

def cards(group):
    return '<ol class="bibliography">' + "".join("<li>"+render_card(e)+"</li>" for e in group) + "</ol>"

def url(m):
    path = m[1]
    return "publications.html" if path == "publications/" else asset(path)

home = re.sub(r"\{\{ '([^']+)' \| relative_url \}\}", url, home)
home = re.sub(r"{% bibliography [^%]*inventoryyear=(\d{4})[^%]*%}", lambda m: cards(e for e in entries if e.get("inventoryyear") == m[1]), home)
(out / "index.html").write_text(home, encoding="utf-8")
index = home.split('<main class="wrap">')[0].replace('href="#', 'href="index.html#').replace("<title>宋文杰", "<title>完整论文列表 · 宋文杰")
index += '<main class="wrap"><p><a href="index.html#papers">← 返回首页</a></p><small>PUBLICATIONS</small><h1>完整论文列表</h1>'
index += cards(sorted(entries, key=lambda e: e["year"], reverse=True)) + "</main></body></html>"
(out / "publications.html").write_text(index, encoding="utf-8")
print(f"Rendered homepage and {len(entries)} bibliography entries into {out}")
