#!/usr/bin/env python3
"""Plan and apply Open Graph / Twitter card fixes across the site."""
import os, re, glob, sys, subprocess
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://redabarakat-showroom.github.io"
DEFAULT = "/showroom-aisle.jpg"
OG_W, OG_H = 1200, 630

def local_path(src):
    if not src: return None
    if src.startswith("http"):
        if not src.startswith(BASE + "/"): return None
        src = src[len(BASE):]
    p = src.split("?")[0].split("#")[0]
    if not p.startswith("/"): return None
    fp = os.path.join(ROOT, p.lstrip("/"))
    return fp if os.path.exists(fp) else None

def first_img(html):
    for m in re.finditer(r'<img[^>]+src="([^"]+)"', html):
        if local_path(m.group(1)): return m.group(1)
    return None

def og_variant(src):
    """1200x630 copy of src; returns the site path of the variant."""
    fp = local_path(src)
    stem = os.path.splitext(os.path.basename(fp))[0]
    out = os.path.join(ROOT, stem + "-og.jpg")
    if os.path.exists(out):
        return "/" + stem + "-og.jpg"
    im = Image.open(fp).convert("RGB")
    w, h = im.size
    target = OG_W / OG_H
    if w / h > target:                       # too wide: trim sides
        nw = int(h * target); x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:                                    # too tall: trim top/bottom
        nh = int(w / target); y = (h - nh) // 3   # bias up: keeps the subject
        im = im.crop((0, y, w, y + nh))
    im = im.resize((OG_W, OG_H), Image.LANCZOS)
    im.save(out, "JPEG", quality=86, optimize=True, progressive=True)
    return "/" + stem + "-og.jpg"

def set_meta(html, prop, value, kind="property"):
    """Replace or insert a meta tag, keeping one instance."""
    pat = re.compile(r'<meta\s+%s="%s"\s+content="[^"]*"\s*/?>' % (kind, re.escape(prop)))
    tag = '<meta %s="%s" content="%s">' % (kind, prop, value)
    if pat.search(html):
        return pat.sub(tag, html, count=1)
    # insert right after og:url if present, else after og:site_name, else before </head>
    for anchor in ('<meta property="og:url"', '<meta property="og:site_name"', '</head>'):
        i = html.find(anchor)
        if i >= 0:
            return html[:i] + tag + html[i:]
    return html

def ensure_twitter(html, title, desc, img):
    out = set_meta(html, "twitter:card", "summary_large_image", "name")
    out = set_meta(out, "twitter:title", title, "name")
    out = set_meta(out, "twitter:description", desc, "name")
    out = set_meta(out, "twitter:image", BASE + img, "name")
    return out

def get_meta(html, prop, kind="property"):
    m = re.search(r'<meta\s+%s="%s"\s+content="([^"]*)"' % (kind, re.escape(prop)), html)
    return m.group(1) if m else None

def fix_page(fp, apply=False):
    rel = os.path.relpath(fp, ROOT)
    html = open(fp, encoding="utf8").read()
    orig = html
    notes = []

    # 1. repair <img src> values missing their extension
    for m in list(re.finditer(r'<img([^>]*?)src="([^"/][^"]*)"', html)):
        src = m.group(2)
        if local_path(src): continue
        if local_path("/" + src + ".jpg"):
            html = html.replace('src="%s"' % src, 'src="/%s.jpg"' % src)
            notes.append("fixed img src " + src)

    title = re.search(r"<title>(.*?)</title>", html, re.S)
    title = title.group(1).strip() if title else ""
    desc = get_meta(html, "description", "name") or get_meta(html, "og:description") or ""

    # 2. og:image
    og = get_meta(html, "og:image")
    if og and not local_path(og):
        og = None
        notes.append("og:image pointed at nothing")
    if not og:
        og = first_img(html) or DEFAULT
        notes.append("og:image added from " + og)
    variant = og_variant(og)
    html = set_meta(html, "og:image", BASE + variant)
    html = set_meta(html, "og:image:width", str(OG_W))
    html = set_meta(html, "og:image:height", str(OG_H))
    html = set_meta(html, "og:image:alt", title)

    # 3. og:url
    if not get_meta(html, "og:url"):
        url = BASE + "/" + rel.replace("index.html", "")
        html = set_meta(html, "og:url", url)
        notes.append("og:url added")

    # 4. twitter
    html = ensure_twitter(html, title, desc, variant)

    if apply and html != orig:
        open(fp, "w", encoding="utf8").write(html)
    return rel, notes

if __name__ == "__main__":
    apply = "--apply" in sys.argv
    targets = sorted(glob.glob(os.path.join(ROOT, "*.html"))) + sorted(glob.glob(os.path.join(ROOT, "articles", "*.html")))
    n = 0
    for fp in targets:
        rel = os.path.relpath(fp, ROOT)
        if rel.startswith("google"):        # search-console verification file
            continue
        rel, notes = fix_page(fp, apply)
        if notes:
            n += 1
            print(("APPLIED " if apply else "PLAN ") + rel + ": " + "; ".join(notes))
    print("pages changed:", n)
