#!/usr/bin/env python3
"""Build site/ from content/projects.json + content/portfolio.md (stdlib only)."""
import json, re, shutil
from html import escape as e
from pathlib import Path

root = Path(__file__).resolve().parent.parent
site = root / "site"
data = json.loads((root / "content/projects.json").read_text())
meta, projects = data["meta"], data["projects"]
md = (root / "content/portfolio.md").read_text()

def section(name):
    m = re.search(rf"^## {name}\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip()

def inline(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(t))

tagline = re.search(r"^\*\*(.+)\*\*$", md, re.M).group(1)
bio = "".join(f"<p>{e(p.strip())}</p>" for p in section("Bio").split("\n\n"))
skills = "".join(f"<li>{inline(l[2:])}</li>" for l in section("Skills").splitlines() if l.startswith("- "))

if site.exists():
    shutil.rmtree(site)
(site / "assets").mkdir(parents=True)
for src in (root / "assets").iterdir():
    if src.is_dir():
        shutil.copytree(src, site / "assets" / src.name)
    else:
        shutil.copy(src, site / "assets" / src.name)
has_resume = (root / "assets/resume.pdf").exists()

linkedin = (f'<a href="{e(meta["linkedin"])}">LinkedIn</a>' if meta.get("linkedin")
            else "<span>LinkedIn: to be added</span>")
resume = ('<a href="assets/resume.pdf">R&eacute;sum&eacute;</a>' if has_resume
          else "<span>R&eacute;sum&eacute;: to be added</span>")

def card(p):
    rows = [("Role", e(p["role"])), ("Stack", e(", ".join(p["stack"]))),
            ("Status", f'<span class="status">{e(p["status"])}</span>'), ("Period", e(p["period"])),
            ("Results", e(p["results"])), ("Code", e(p["repo_visibility"]))]
    if p.get("notes"):
        rows.append(("Note", e(p["notes"])))
    for k, u in (p.get("links") or {}).items():
        rows.append((k.title(), f'<a href="{e(u)}">{e(u)}</a>'))
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
    imgs = "".join(f'<img src="{e(s)}" alt="{e(p["name"])} screenshot" loading="lazy">'
                   for s in p.get("screenshots") or [])
    return (f'<article class="card" id="{e(p["id"])}"><h3>{e(p["name"])}</h3>'
            f'<p class="pitch">{e(p["pitch"])}</p><dl>{dl}</dl>{imgs}</article>')

groups = {}
for p in projects:
    groups.setdefault(p["group"], []).append(p)
body = "".join(f"<section><h2>{e(g)}</h2><div class='cards'>{''.join(card(p) for p in ps)}</div></section>"
               for g, ps in groups.items())

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(meta['owner'])} - Portfolio</title>
<link rel="stylesheet" href="style.css"></head><body>
<header><h1>{e(meta['owner'])}</h1><p class="tag">{e(tagline)}</p>
<p class="contact"><a href="mailto:{e(meta['contact'])}">{e(meta['contact'])}</a> ·
<a href="https://github.com/{e(meta['handle'])}">GitHub: {e(meta['handle'])}</a> · {linkedin} · {resume}</p></header>
<main><section><h2>About</h2>{bio}</section>
<section><h2>Skills</h2><ul class="skills">{skills}</ul></section>
<h2 class="count">Projects ({len(projects)})</h2>
<p class="note">Status words are literal. Private and local-only repos are listed so you know they exist.</p>
{body}</main></body></html>"""
(site / "index.html").write_text(html)

(site / "style.css").write_text("""
:root{--fg:#1d2330;--mut:#5b6475;--bg:#f6f7f9;--card:#fff;--ac:#1b5fd1}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,sans-serif;color:var(--fg);background:var(--bg)}
header{background:#101828;color:#fff;padding:2.5rem 1.5rem}header a{color:#9cc2ff}
h1{margin:0}.tag{color:#c9d3e6;margin:.3rem 0}main{max-width:1100px;margin:0 auto;padding:1rem 1.5rem 3rem}
h2{border-bottom:2px solid #dde1e8;padding-bottom:.3rem;margin-top:2.2rem}a{color:var(--ac)}
.skills{padding-left:1.1rem}.skills li{margin:.4rem 0}
@media(min-width:800px){.skills{columns:2}}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(480px,1fr));gap:1rem}
@media(max-width:560px){.cards{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid #dde1e8;border-radius:8px;padding:1rem 1.2rem}
.card h3{margin:.1rem 0}.pitch{color:var(--mut);margin-top:.2rem}
dl{display:grid;grid-template-columns:5.5rem 1fr;gap:.25rem .8rem;font-size:.92rem}
dt{font-weight:600;color:var(--mut)}dd{margin:0;overflow-wrap:anywhere}
.status{background:#eef3ff;border-radius:4px;padding:0 .4rem;font-weight:600}
.card img{max-width:100%;border-radius:6px;margin-top:.6rem;border:1px solid #dde1e8}
.note{color:var(--mut)}
""")
print(f"built {len(projects)} projects in {len(groups)} groups -> {site}")
