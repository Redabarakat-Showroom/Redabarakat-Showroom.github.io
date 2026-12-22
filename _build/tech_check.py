#!/usr/bin/env python3
"""Technical SEO pass: links, orphans, titles, canonicals, sitemap coverage."""
import os, re, json, glob, subprocess, urllib.request, concurrent.futures
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://redabarakat-showroom.github.io"
os.chdir(ROOT)

pages = sorted(glob.glob("*.html")) + sorted(glob.glob("articles/*.html"))
pages = [p for p in pages if not os.path.basename(p).startswith("google")]
url_of = lambda p: (BASE + "/" if p == "index.html" else BASE + "/" + p)

# ---------- internal link graph ----------
inbound = defaultdict(set)
broken = []
links_from = {}
for p in pages:
    s = open(p, encoding="utf8").read()
    hrefs = re.findall(r'href="([^"#?]+)', s)
    tgt = set()
    for h in hrefs:
        if h.startswith("http"):
            if not h.startswith(BASE): continue
            h = h[len(BASE):] or "/"
        if not h.startswith("/"): continue
        if h == "/": h = "/index.html"
        tgt.add(h)
    links_from[p] = tgt
    for t in tgt:
        rel = t.lstrip("/")
        if rel.endswith("/"): rel += "index.html"
        if os.path.exists(rel) and rel.endswith(".html"):
            if rel != p: inbound[rel].add(p)
        elif rel.endswith(".html"):
            broken.append((p, t))

pages_set = set(pages)
orphans = [p for p in pages if p != "index.html" and not (inbound[p] & pages_set)]

# article -> section page, section page -> article hub
arts = [p for p in pages if p.startswith("articles/") and not os.path.basename(p).startswith("hub-")]
hubs = [p for p in pages if os.path.basename(p).startswith("hub-")]
hub_of = {}
for h in hubs:
    s = open(h, encoding="utf8").read()
    m = re.search(r'href="(/[^"]+\.html)"[^>]*>صفحة القسم', s)
    hub_of[h] = m.group(1) if m else None
no_section = []
for a in arts:
    ok = any(t.endswith(".html") and not t.startswith("/articles/") for t in links_from[a])
    if not ok: no_section.append(a)
hub_no_section = [h for h, v in hub_of.items() if not v]

# ---------- head checks ----------
titles, descs = defaultdict(list), defaultdict(list)
bad_canon, missing_canon = [], []
for p in pages:
    s = open(p, encoding="utf8").read()
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    if t: titles[t.group(1).strip()].append(p)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if d: descs[d.group(1)].append(p)
    c = re.search(r'<link rel="canonical" href="([^"]*)"', s)
    if not c: missing_canon.append(p)
    elif c.group(1) != url_of(p): bad_canon.append((p, c.group(1)))

dup_titles = {k: v for k, v in titles.items() if len(v) > 1}
dup_descs = {k: v for k, v in descs.items() if len(v) > 1}

# ---------- sitemap coverage ----------
sm = open("sitemap.xml", encoding="utf8").read()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
sm_set = set(locs)
expected = {url_of(p) for p in pages}
missing_from_sitemap = sorted(expected - sm_set)
extra_in_sitemap = sorted(sm_set - expected)

# ---------- live status ----------
def head(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=25)
        return u, r.status
    except Exception as e:
        return u, getattr(e, "code", str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    res = list(ex.map(head, sorted(sm_set)))
not200 = [(u, s) for u, s in res if s != 200]

print(json.dumps({
    "pages": len(pages), "articles": len(arts), "hubs": len(hubs),
    "sitemap_urls": len(locs), "live_200": sum(1 for _, s in res if s == 200), "not_200": not200,
    "broken_internal_links": broken[:15], "broken_count": len(broken),
    "orphans": orphans, "articles_without_section_link": no_section, "hub_without_section": hub_no_section,
    "dup_titles": dup_titles, "dup_descs": list(dup_descs)[:5], "dup_desc_count": len(dup_descs),
    "missing_canonical": missing_canon, "wrong_canonical": bad_canon,
    "missing_from_sitemap": missing_from_sitemap, "extra_in_sitemap": extra_in_sitemap,
}, ensure_ascii=False, indent=1))
