#!/usr/bin/env python3
"""Meta audit across every published HTML page."""
import os, re, json, sys, glob
from collections import defaultdict
from html.parser import HTMLParser
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://redabarakat-showroom.github.io"

class Head(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = None
        self.metas = []          # list of dict(attrs)
        self.canonical = None
        self.jsonld = []         # raw strings
        self._in_title = False
        self._in_jsonld = False
        self._buf = []
        self.h1 = []
        self._in_h1 = False
        self._h1buf = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True; self._buf = []
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            if (a.get("rel") or "").lower() == "canonical":
                self.canonical = a.get("href")
            self.links.append(a)
        elif tag == "script":
            if (a.get("type") or "").lower() == "application/ld+json":
                self._in_jsonld = True; self._buf = []
        elif tag == "h1":
            self._in_h1 = True; self._h1buf = []
    def handle_endtag(self, tag):
        if tag == "title" and self._in_title:
            self._in_title = False
            self.title = "".join(self._buf).strip()
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append("".join(self._buf).strip())
        elif tag == "h1" and self._in_h1:
            self._in_h1 = False
            self.h1.append("".join(self._h1buf).strip())
    def handle_data(self, data):
        if self._in_title: self._buf.append(data)
        if self._in_jsonld: self._buf.append(data)
        if self._in_h1: self._h1buf.append(data)

def meta_get(metas, key, val=None):
    for m in metas:
        name = (m.get("name") or m.get("property") or "").lower()
        if name == key.lower():
            if val is None or (m.get("content") or "").lower() == val.lower():
                return m.get("content")
    return None

def img_size(url_or_path):
    """Resolve an og:image URL to a local file and return (w,h)."""
    p = url_or_path
    if p.startswith("http"):
        if not p.startswith(SITE):
            return None, "external"
        p = p[len(SITE):]
    p = p.split("?")[0].lstrip("/")
    fp = os.path.join(ROOT, p)
    if not os.path.exists(fp):
        return None, "missing file: " + p
    try:
        with Image.open(fp) as im:
            return im.size, fp
    except Exception as e:
        return None, "unreadable: %s (%s)" % (p, e)

def jld_types(obj, acc):
    if isinstance(obj, dict):
        t = obj.get("@type")
        if isinstance(t, str): acc.append((t, obj))
        elif isinstance(t, list):
            for x in t: acc.append((x, obj))
        for v in obj.values():
            jld_types(v, acc)
    elif isinstance(obj, list):
        for v in obj: jld_types(v, acc)
    return acc

def validate_jld(t, obj):
    """Return list of problems for one typed node."""
    probs = []
    if t in ("Article", "BlogPosting", "NewsArticle", "TechArticle"):
        for f in ("headline", "datePublished", "author"):
            if not obj.get(f): probs.append("Article missing " + f)
        if obj.get("image") is None: probs.append("Article missing image")
    elif t == "FAQPage":
        me = obj.get("mainEntity")
        if not me: probs.append("FAQPage missing mainEntity")
        else:
            for q in (me if isinstance(me, list) else [me]):
                if not q.get("name"): probs.append("Question missing name")
                if not q.get("acceptedAnswer"): probs.append("Question missing acceptedAnswer")
    elif t == "BreadcrumbList":
        el = obj.get("itemListElement")
        if not el: probs.append("BreadcrumbList missing itemListElement")
        else:
            for it in (el if isinstance(el, list) else [el]):
                if it.get("position") is None or not it.get("name"):
                    probs.append("breadcrumb item missing position/name")
    elif t in ("LocalBusiness", "Store", "HomeAndConstructionBusiness", "HardwareStore"):
        for f in ("name", "address", "telephone"):
            if not obj.get(f): probs.append(t + " missing " + f)
    return probs

pages = []
for fp in sorted(glob.glob(os.path.join(ROOT, "*.html"))) + sorted(glob.glob(os.path.join(ROOT, "articles", "*.html"))):
    rel = os.path.relpath(fp, ROOT)
    with open(fp, encoding="utf8") as f:
        html = f.read()
    h = Head(); h.feed(html)
    url = SITE + "/" + rel
    rec = {
        "file": rel,
        "url": url,
        "lang": h.lang,
        "title": h.title,
        "title_len": len(h.title or ""),
        "desc": meta_get(h.metas, "description"),
        "canonical": h.canonical,
        "robots": meta_get(h.metas, "robots"),
        "og_title": meta_get(h.metas, "og:title"),
        "og_desc": meta_get(h.metas, "og:description"),
        "og_image": meta_get(h.metas, "og:image"),
        "og_url": meta_get(h.metas, "og:url"),
        "og_type": meta_get(h.metas, "og:type"),
        "og_site": meta_get(h.metas, "og:site_name"),
        "og_locale": meta_get(h.metas, "og:locale"),
        "tw_card": meta_get(h.metas, "twitter:card"),
        "tw_title": meta_get(h.metas, "twitter:title"),
        "tw_desc": meta_get(h.metas, "twitter:description"),
        "tw_image": meta_get(h.metas, "twitter:image"),
        "h1": h.h1,
        "jsonld_raw": h.jsonld,
        "types": [],
        "jld_problems": [],
        "jld_parse_errors": [],
    }
    rec["desc_len"] = len(rec["desc"] or "")
    if rec["og_image"]:
        size, info = img_size(rec["og_image"])
        rec["og_image_size"] = list(size) if size else None
        rec["og_image_info"] = info if not size else None
    else:
        rec["og_image_size"] = None
        rec["og_image_info"] = "no og:image"
    for raw in h.jsonld:
        try:
            data = json.loads(raw)
        except Exception as e:
            rec["jld_parse_errors"].append(str(e)[:120])
            continue
        acc = []
        jld_types(data, acc)
        seen = set()
        for t, obj in acc:
            if t in seen: continue
            seen.add(t)
            rec["types"].append(t)
            rec["jld_problems"].extend(validate_jld(t, obj))
    pages.append(rec)

# cross-page duplicate detection
by_title = defaultdict(list); by_desc = defaultdict(list)
for p in pages:
    if p["title"]: by_title[p["title"]].append(p["file"])
    if p["desc"]: by_desc[p["desc"]].append(p["file"])

json.dump(pages, open("/tmp/meta_audit.json", "w"), ensure_ascii=False, indent=1)

# ---- summary ----
print("pages:", len(pages))
def cnt(key):
    return sum(1 for p in pages if p[key])
print("with title:", cnt("title"), "| with desc:", cnt("desc"), "| with canonical:", cnt("canonical"),
      "| with og:image:", cnt("og_image"), "| with twitter:card:", cnt("tw_card"), "| with lang:", cnt("lang"))
print("desc missing:", [p["file"] for p in pages if not p["desc"]])
print("desc short(<70):", [(p["file"], p["desc_len"]) for p in pages if p["desc"] and p["desc_len"] < 70])
print("desc long(>165):", [(p["file"], p["desc_len"]) for p in pages if p["desc_len"] > 165])
print("title long(>62):", [(p["file"], p["title_len"]) for p in pages if p["title_len"] > 62])
print("title short(<20):", [(p["file"], p["title_len"]) for p in pages if p["title_len"] < 20])
print("dup titles:", {k: v for k, v in by_title.items() if len(v) > 1})
print("dup descs:", {k[:60]: v for k, v in by_desc.items() if len(v) > 1})
print("no og:image:", [p["file"] for p in pages if not p["og_image"]])
print("og:image problems:", [(p["file"], p["og_image_info"]) for p in pages if p["og_image_info"]])
print("og:image sizes:", sorted({tuple(p["og_image_size"]) for p in pages if p["og_image_size"]}))
print("no og:url:", [p["file"] for p in pages if not p["og_url"]])
print("no twitter card:", [p["file"] for p in pages if not p["tw_card"]])
print("no canonical:", [p["file"] for p in pages if not p["canonical"]])
print("canonical != url:", [(p["file"], p["canonical"]) for p in pages if p["canonical"] and p["canonical"] != p["url"]])
print("robots:", sorted({(p["robots"] or "-") for p in pages}))
print("langs:", sorted({(p["lang"] or "-") for p in pages}))
print("jld parse errors:", [(p["file"], p["jld_parse_errors"]) for p in pages if p["jld_parse_errors"]])
type_count = defaultdict(int)
for p in pages:
    for t in set(p["types"]): type_count[t] += 1
print("jld types:", dict(sorted(type_count.items(), key=lambda x: -x[1])))
print("pages with no jsonld:", [p["file"] for p in pages if not p["jsonld_raw"]])
print("jld problems:", [(p["file"], p["jld_problems"]) for p in pages if p["jld_problems"]][:30])
print("h1 issues:", [(p["file"], p["h1"]) for p in pages if len(p["h1"]) != 1][:15])
