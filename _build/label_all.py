import re, os, json

REAL_MARKERS = ['من داخل المعرض', 'من معرض', 'قنوات الموردين', 'صور الموردين', 'صورة من المعرض']
pages = [os.path.join('articles', f) for f in sorted(os.listdir('articles')) if f.endswith('.html')]
pages += [f for f in sorted(os.listdir('.')) if f.endswith('.html')]
total_changed = 0
report = []
for p in pages:
    s = open(p, encoding='utf-8').read()
    orig = s
    n = 0
    for m in list(re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S)):
        blk = m.group(0)
        if '<img' not in blk:
            continue
        capm = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', blk, re.S)
        if not capm:
            continue
        cap = capm.group(1)
        if 'صورة توضيحية' in cap or any(x in cap for x in REAL_MARKERS):
            continue
        s = s.replace(blk, blk.replace(cap, 'صورة توضيحية — ' + cap, 1), 1)
        n += 1
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s)
        total_changed += n
        report.append((p, n))
print('files changed:', len(report), 'captions labelled:', total_changed)

# verify immediately
bad = []
for p in pages:
    s = open(p, encoding='utf-8').read()
    for m in re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S):
        blk = m.group(0)
        if '<img' not in blk or '<figcaption' not in blk:
            continue
        cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', blk, re.S).group(1)
        if 'صورة توضيحية' not in cap and not any(x in cap for x in REAL_MARKERS):
            bad.append((p, cap[:50]))
print('remaining unlabeled raster figures:', len(bad))
for b in bad:
    print('  ', b)
