import re
p = 'articles/ikhtiyar-hawd-almatbakh.html'
s = open(p, encoding='utf-8').read()
print('figures:', len(re.findall(r'<figure\b', s)))
ms = list(re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S))
print('blocks:', len(ms))
for m in ms:
    blk = m.group(0)
    if 'new-double-bowl' in blk:
        print('HAS IMG', '<img' in blk)
        capm = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', blk, re.S)
        print('capm', bool(capm))
        if capm:
            print('cap:', repr(capm.group(1)[:40]))
            print('label present:', 'صورة توضيحية' in capm.group(1))
            print('markers:', [x for x in ['من داخل المعرض', 'من معرض', 'قنوات الموردين', 'صور الموردين'] if x in capm.group(1)])
