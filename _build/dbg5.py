import re
p = 'articles/ikhtiyar-hawd-almatbakh.html'
s = open(p, encoding='utf-8').read()
print('count:', s.count('صورة توضيحية'))
for m in re.finditer(r'<figcaption([^>]*)>(.{0,60})', s, re.S):
    print(repr(m.group(0)[:90]))
