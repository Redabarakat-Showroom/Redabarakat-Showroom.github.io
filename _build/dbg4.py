import re

p = 'articles/ikhtiyar-hawd-almatbakh.html'
s = open(p, encoding='utf-8').read()
ms = list(re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S))
print('blocks', len(ms))
for i, m in enumerate(ms):
    blk = m.group(0)
    im = re.search(r'<img[^>]*src="([^"]+)"', blk)
    cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', blk, re.S)
    print(i, (im.group(1) if im else 'noimg'), '|', (cap.group(1)[:40] if cap else 'NOCAP'))
