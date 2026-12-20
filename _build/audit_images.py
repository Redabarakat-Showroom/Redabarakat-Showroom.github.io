import re, json, glob, os
IMG = re.compile(r'<img\b[^>]*>', re.S)


def attr(tag, name):
    m = re.search(name + r'\s*=\s*"([^"]*)"', tag)
    return m.group(1) if m else ''


rows = []
files = sorted(glob.glob('articles/*.html')) + sorted([x for x in glob.glob('*.html') if x not in ('404.html', 'articles.html', 'index.html')])
for f in files:
    slug = os.path.basename(f)[:-5]
    s = open(f, encoding='utf-8').read()
    h1 = re.search(r'<h1>(.*?)</h1>', s, re.S)
    h1 = re.sub(r'<[^>]+>', '', h1.group(1)).strip() if h1 else slug
    heroblk = re.search(r'<div class="hero">(.*?)</div></div>', s, re.S)
    hero = None
    if heroblk:
        m = IMG.search(heroblk.group(1))
        if m:
            hero = dict(src=attr(m.group(0), 'src'), alt=attr(m.group(0), 'alt'))
    parts = re.split(r'(<h2[^>]*>.*?</h2>)', s, re.S)
    sec = '(intro)'
    figs = []
    for chunk in parts:
        m = re.match(r'<h2[^>]*>(.*?)</h2>', chunk, re.S)
        if m:
            sec = re.sub(r'<[^>]+>', '', m.group(1)).strip()
            continue
        for fm in re.finditer(r'<figure\b.*?</figure>', chunk, re.S):
            blk = fm.group(0)
            im = IMG.search(blk)
            cap = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", blk, re.S)
            kind = 'img' if im else ('svg' if '<svg' in blk else 'none')
            figs.append(dict(sec=sec, kind=kind,
                             src=attr(im.group(0), 'src') if im else '',
                             alt=attr(im.group(0), 'alt') if im else '',
                             cap=re.sub(r'<[^>]+>', '', cap.group(1)).strip() if cap else ''))
    rows.append(dict(slug=slug, h1=h1, hero=hero, figs=figs))

json.dump(rows, open('/tmp/audit2.json', 'w'), ensure_ascii=False)
print('pages', len(rows))
print('no image at all:', [r['slug'] for r in rows if not r['hero'] and not any(f['kind'] != 'none' for f in r['figs'])])
print()
print('no inline figure:', [r['slug'] for r in rows if not any(f['kind'] != 'none' for f in r['figs'])])
nocap = [(r['slug'], fg['sec'], fg['kind'], fg['src']) for r in rows for fg in r['figs'] if fg['kind'] != 'none' and not fg['cap']]
print()
print('figures without caption:', len(nocap))
for x in nocap:
    print('  ', x)
srcs = sorted({fg['src'] for r in rows for fg in r['figs'] if fg['src']} | {r['hero']['src'] for r in rows if r['hero']})
open('/tmp/srcs.txt', 'w').write('\n'.join(srcs))
print()
print('unique raster srcs:', len(srcs))
print('svg figures:', sum(1 for r in rows for fg in r['figs'] if fg['kind'] == 'svg'))
