#!/usr/bin/env python3
"""Renders docs/*.md into a static site. Usage: python3 tools/build_docs.py [output-folder]
Needs: pip install markdown"""
import html, pathlib, re, shutil, sys
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"
REPO = "https://github.com/dvpropertyinspections-blip/company-books"
NAV = [("Start", [("index", "Overview"), ("install", "Install"), ("getting-started", "Getting started")]),
       ("Using it", [("transactions", "Transactions"), ("receipts", "Receipts"), ("sales", "Sales"), ("purchases", "Purchases"),
                     ("reconcile", "Reconcile"), ("gst-and-tax", "GST and tax"), ("reports", "Reports and year-end"),
                     ("dashboard", "Dashboard and check"), ("assistant", "Assistant"), ("backup", "Backups and devices"), ("setup", "Setup reference")]),
       ("More", [("faq", "Questions"), ("developers", "For developers")])]

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#07130d);--ink:light-dark(#0b0b10,#e6f3ec);--mut:light-dark(#56625b,#9cb3a6);--line:light-dark(#dde6e0,#1d3629);--mist:light-dark(#eafaf2,#0d2018);--g:light-dark(#00a862,#2fd28a);--code:light-dark(#f4f7f5,#0f2219)}
*{box-sizing:border-box}html{scroll-padding-top:76px}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif}
a{color:var(--g)}h1,h2,h3{font-family:"Space Grotesk",Inter,sans-serif;font-weight:500;line-height:1.15}h1{font-size:40px;margin:8px 0 14px}h2{font-size:27px;margin:44px 0 10px;padding-top:6px;border-top:1px solid var(--line)}h3{font-size:20px;margin:28px 0 6px}
header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}header .in{max-width:1280px;margin:auto;padding:0 20px;display:flex;align-items:center;gap:16px;min-height:60px}
.brand{font:700 20px "Space Grotesk",sans-serif;color:var(--ink);text-decoration:none;display:flex;align-items:center;gap:10px}.brand img{width:30px;height:30px}
header nav{margin-left:auto;display:flex;gap:6px}header nav a{padding:8px 12px;border-radius:10px;text-decoration:none;color:var(--ink);font-weight:500;font-size:15px}header nav a:hover{background:var(--mist)}
#mt{display:none;margin-left:auto;min-height:40px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:none;color:inherit;font:inherit}
.wrap{max-width:1280px;margin:auto;display:grid;grid-template-columns:240px minmax(0,1fr);gap:40px;padding:0 20px}
aside{position:sticky;top:60px;align-self:start;max-height:calc(100vh - 60px);overflow:auto;padding:24px 0}
aside b{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);margin:18px 0 6px}aside a{display:block;padding:6px 10px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:15px}aside a:hover{background:var(--mist)}aside a.on{background:var(--mist);color:var(--g);font-weight:600}
main{padding:28px 0 80px;max-width:900px}main img{max-width:100%;border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 26px rgb(0 0 0/.08);margin:12px 0}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:15.5px;display:block;overflow-x:auto}td,th{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{font-size:13px;color:var(--mut);font-weight:600}thead th:empty{display:none}
code{background:var(--code);padding:1px 6px;border-radius:6px;font-size:.9em}pre{background:var(--code);padding:14px 16px;border-radius:12px;overflow:auto;font-size:14px;line-height:1.5}pre code{background:none;padding:0}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0 8px}.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 18px;border-radius:12px;border:1px solid var(--line);text-decoration:none;color:var(--ink);font-weight:600}.btn.p{background:var(--g);border-color:var(--g);color:#fff}
.gallery p{display:grid;align-items:start;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.phones p{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.gallery img,.phones img{margin:0;cursor:zoom-in}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:56px;padding-top:20px;border-top:1px solid var(--line)}.pager a{text-decoration:none;font-weight:600}
footer{color:var(--mut);font-size:14px;margin-top:30px}
#zoom{position:fixed;inset:0;background:rgb(0 0 0/.85);display:grid;place-items:center;z-index:20;padding:20px;cursor:zoom-out}#zoom img{max-width:100%;max-height:100%;border:0;margin:0}
@media(max-width:900px){.wrap{grid-template-columns:1fr}aside{display:none;position:static;max-height:none}aside.open{display:block}#mt{display:block}header nav{display:none}h1{font-size:32px}.phones p{grid-template-columns:repeat(2,minmax(0,1fr))}.gallery p{grid-template-columns:1fr}}
"""

PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Company Books</title><meta name="description" content="{desc}"><link rel="icon" href="icon.png">
<link href="app/vendor/fonts/fonts.css" rel="stylesheet"><link href="style.css" rel="stylesheet"></head><body>
<header><div class="in"><a class="brand" href="index.html"><img src="icon.png" alt="">Company Books</a>
<nav><a href="install.html">Install</a><a href="getting-started.html">Docs</a><a href="app/">Try it</a><a href="{repo}">GitHub</a><a href="{repo}/releases/latest">Download</a></nav>
<button id="mt" aria-expanded="false">Menu</button></div></header>
<div class="wrap"><aside id="side">{side}</aside><main>{body}<div class="pager">{prev}{next}</div>
<footer>Company Books is open source. It helps you keep good books; it isn't tax or accounting advice. <a href="{repo}">Source on GitHub</a>.</footer></main></div>
<script>document.getElementById('mt').onclick=e=>{{const s=document.getElementById('side');s.classList.toggle('open');e.target.setAttribute('aria-expanded',s.classList.contains('open'))}};
document.addEventListener('click',e=>{{const i=e.target.closest('main img');if(!i)return;const z=document.createElement('div');z.id='zoom';z.innerHTML='<img alt="">';z.firstChild.src=i.src;z.onclick=()=>z.remove();document.body.append(z)}});</script>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "style.css").write_text(CSS, encoding="utf-8")
    shutil.copy(ROOT / "build" / "icon.png", OUT / "icon.png")
    if (DOCS / "img").is_dir():
        shutil.copytree(DOCS / "img", OUT / "img", dirs_exist_ok=True)
    order = [slug for _, items in NAV for slug, _ in items]
    names = {slug: name for _, items in NAV for slug, name in items}
    for i, slug in enumerate(order):
        src = (DOCS / f"{slug}.md").read_text(encoding="utf-8")
        md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "md_in_html", "attr_list"])
        body = md.convert(re.sub(r"\]\(([\w-]+)\.md(#[\w-]+)?\)", r"](\1.html\2)", src))
        title = re.search(r"^# (.+)$", src, re.M).group(1)
        first = re.sub(r"<[^>]+>", "", body.split("</p>")[0].split("<p>")[-1])
        side = "".join(f"<b>{g}</b>" + "".join(f'<a href="{s}.html"{" class=on" if s == slug else ""}>{n}</a>' for s, n in items) for g, items in NAV)
        prev = f'<a href="{order[i-1]}.html">← {names[order[i-1]]}</a>' if i else "<span></span>"
        nxt = f'<a href="{order[i+1]}.html">{names[order[i+1]]} →</a>' if i + 1 < len(order) else "<span></span>"
        (OUT / f"{slug}.html").write_text(PAGE.format(title=html.escape(title), desc=html.escape(first[:180]), side=side, body=body, prev=prev, next=nxt, repo=REPO), encoding="utf-8")
        print("docs:", slug)


if __name__ == "__main__":
    main()
