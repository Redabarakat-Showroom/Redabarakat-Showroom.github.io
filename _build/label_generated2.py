import re, os

REAL_MARKERS = ['من داخل المعرض', 'من معرض', 'قنوات الموردين', 'صور الموردين', 'صورة من المعرض']
pages = [os.path.join('articles', f) for f in sorted(os.listdir('articles')) if f.endswith('.html')]
pages += [f for f in sorted(os.listdir('.')) if f.endswith('.html')]
changed = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    orig = s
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
        newblk = blk.replace(cap, 'صورة توضيحية — ' + cap, 1)
        s = s.replace(blk, newblk, 1)
        changed += 1
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s)
print('captions labelled:', changed)
