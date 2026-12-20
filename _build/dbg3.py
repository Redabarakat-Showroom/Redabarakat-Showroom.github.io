import re

REAL_MARKERS = ['من داخل المعرض', 'من معرض', 'قنوات الموردين', 'صور الموردين', 'صورة من المعرض']
p = 'articles/ikhtiyar-hawd-almatbakh.html'
s = open(p, encoding='utf-8').read()
orig = s
changed = 0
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
    before = s
    s = s.replace(blk, newblk, 1)
    if s == before:
        print('REPLACE FAILED for', cap[:40])
    changed += 1
print('changed', changed)
open(p, 'w', encoding='utf-8').write(s)
