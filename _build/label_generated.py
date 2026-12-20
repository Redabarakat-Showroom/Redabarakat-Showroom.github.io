import re, os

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
        newcap = 'صورة توضيحية — ' + cap
        newblk = blk.replace(cap, newcap, 1)
        s = s.replace(blk, newblk, 1)
        changed += 1
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s)
print('captions labelled:', changed)
