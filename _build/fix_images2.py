import re, json, os

# ---------- A) replace two images that break the no-logo / no-text rule ----------
REPL = {
    '/epoxy-grout-mixing-application': '/tile-grout-joint-width-2-3mm',
    '/polished-granite-slab-kitchen-countertop': '/granite-surface',
}
targets = ['_build/bodies/anwa-al-robat-wa-ard-alfasil.html',
           '_build/bodies/ghranit-lilmatabikh.html',
           'articles/anwa-al-robat-wa-ard-alfasil.html',
           'articles/ghranit-lilmatabikh.html',
           'ghranit.html']
for p in targets:
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    orig = s
    for bad, good in REPL.items():
        s = s.replace(bad + '.jpg', good + '.jpg').replace(bad + '.webp', good + '.webp')
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s)
        print('replaced in', p)

# hub hero in data.json
d = json.load(open('_build/data.json', encoding='utf-8'))
h = d['hubs']['hub-ghranit']
if h.get('hero_jpg', '').startswith('/polished-granite-slab'):
    h['hero_jpg'] = '/granite-surface.jpg'
    h['hero_webp'] = '/granite-surface.webp'
    json.dump(d, open('_build/data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('hub-ghranit hero swapped')

# ---------- B) label generated images that carry no «صورة توضيحية» ----------
GENERATED = [
    'new-double-bowl-kitchen-sink.jpg', 'new-granite-slab-natural-veins-closeup.jpg',
    'new-vanity-cabinet-depth-and-drain-clearance.jpg', 'new-one-piece-vs-two-piece-toilet.jpg',
    'new-bathroom-wall-layout-mirror-accessories.jpg', 'new-matching-finish-accessories-set.jpg',
    'sink-chrome.jpg', 'sinks.jpg', 'toilet-drain.jpg', 'toilets.jpg',
    'bathroom-mixer-finishes-chrome-matte.jpg', 'moisture-resistant-bathroom-vanity-cabinet.jpg',
    'countertop-basin-installation-height.jpg', 'washbasins.jpg', 'granite-care.jpg',
    'concealed-shower-mixer-installation.jpg', 'mixer-wall-finishes.jpg', 'led-bathroom-mirror-anti-fog.jpg',
    'shower-tray-with-cabin.jpg', 'outdoor-porcelain-paving-terrace-garden.jpg',
    'large-format-porcelain-slab-160x320-showroom.jpg', 'ceramic.jpg',
]
pages = [os.path.join('articles', f) for f in sorted(os.listdir('articles')) if f.endswith('.html')]
pages += [f for f in sorted(os.listdir('.')) if f.endswith('.html')]
changed = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    orig = s
    for m in list(re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S)):
        blk = m.group(0)
        capm = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', blk, re.S)
        if not capm:
            continue
        cap = capm.group(1)
        if 'صورة توضيحية' in cap:
            continue
        if not any(g in blk for g in GENERATED):
            continue
        newcap = 'صورة توضيحية — ' + re.sub(r'^صورة من قنوات الموردين — ', '', cap)
        newblk = blk.replace(cap, newcap, 1)
        s = s.replace(blk, newblk, 1)
        changed += 1
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s)
print('captions labelled:', changed)
