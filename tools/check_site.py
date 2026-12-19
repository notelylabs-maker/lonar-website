"""Checks every .html in the repo root: links, anchors, ids, titles, descriptions, alt, h1, noindex, asset versions."""
import re, sys, pathlib
from html.parser import HTMLParser
ROOT = pathlib.Path(__file__).resolve().parent.parent
class P(HTMLParser):
    def __init__(s): super().__init__(); s.ids=[]; s.links=[]; s.imgs=[]; s.h1=0; s.title=""; s._t=False; s.meta={}; s.assets=[]
    def handle_starttag(s, tag, a):
        a = dict(a)
        if "id" in a: s.ids.append(a["id"])
        if tag == "a" and "href" in a: s.links.append(a["href"])
        if tag == "img": s.imgs.append(a)
        if tag == "h1": s.h1 += 1
        if tag == "title": s._t = True
        if tag == "meta" and "name" in a: s.meta[a["name"]] = a.get("content","")
        for k in ("href","src"):
            if k in a and re.search(r"\.(css|js)\?v=", a[k]): s.assets.append(a[k])
    def handle_endtag(s, tag):
        if tag == "title": s._t = False
    def handle_data(s, d):
        if s._t: s.title += d
pages = {p.name: P() for p in ROOT.glob("*.html")}
for name, p in pages.items(): p.feed((ROOT/name).read_text(encoding="utf-8"))
issues = []
titles, descs, versions = {}, {}, set()
for name, p in pages.items():
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup: issues.append(f"{name}: duplicate ids {dup}")
    if p.h1 != 1: issues.append(f"{name}: {p.h1} <h1> tags")
    for img in p.imgs:
        if "alt" not in img: issues.append(f"{name}: img without alt {img.get('src')}")
        src = img.get("src","")
        if src and not src.startswith(("http","data:")) and not (ROOT/src.split("?")[0]).exists():
            issues.append(f"{name}: missing image {src}")
    titles.setdefault(p.title.strip(), []).append(name)
    descs.setdefault(p.meta.get("description",""), []).append(name)
    if "noindex" not in p.meta.get("robots",""): issues.append(f"{name}: no noindex (OK only after launch)")
    versions.update(re.findall(r"\?v=(\w+)", " ".join(p.assets)))
    for href in p.links:
        if href.startswith(("http","mailto:","tel:","https://wa.me")): continue
        path, _, anchor = href.partition("#")
        target = path.split("?")[0] or name
        if target not in pages and not (ROOT/target).exists(): issues.append(f"{name}: broken link {href}")
        elif anchor and target in pages and anchor not in pages[target].ids: issues.append(f"{name}: broken anchor {href}")
for t, ns in titles.items():
    if len(ns) > 1 or not t: issues.append(f"duplicate/empty title '{t}': {ns}")
for d, ns in descs.items():
    if len(ns) > 1 or not d: issues.append(f"duplicate/empty description: {ns}")
if len(versions) > 1: issues.append(f"mixed asset versions: {versions}")
checks = [l for p in ROOT.glob("*.html") for l in p.read_text(encoding="utf-8").splitlines() if "[CHECK]" in l]
print("\n".join(issues) or "0 issues"); print(f"[CHECK] notes in pages: {len(checks)}")
sys.exit(1 if issues else 0)
