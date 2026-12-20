import re
s = open('articles/ikhtiyar-hawd-almatbakh.html', encoding='utf-8').read()
for m in re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S):
    blk = m.group(0)
    if 'حوضان يفيدان' in blk:
        print('HAS IMG:', '<img' in blk)
        print('CAP PREFIX:', blk[blk.find('<figcaption'):blk.find('<figcaption') + 120])
        print('BLOCK START:', blk[:160])
