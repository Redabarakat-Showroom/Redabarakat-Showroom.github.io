import re, os, json

REAL = ['من داخل المعرض', 'من معرض', 'قنوات الموردين', 'صور الموردين', 'صورة من المعرض']
pages = [os.path.join('articles', f) for f in sorted(os.listdir('articles')) if f.endswith('.html')]
pages += [f for f in sorted(os.listdir('.')) if f.endswith('.html')]
todo = []
for p in pages:
    s = open(p, encoding='utf-8').read()
    for m in re.finditer(r'<figcaption([^>]*)>(.*?)</figcaption>', s, re.S):
        cap = m.group(2)
        if 'صورة توضيحية' in cap or any(x in cap for x in REAL):
            continue
        todo.append((p, m.group(0), cap))
print('captions to label:', len(todo))
done = 0
for p, whole, cap in todo:
    s = open(p, encoding='utf-8').read()
    new = whole.replace('>' + cap + '<', '>صورة توضيحية — ' + cap + '<', 1)
    if new != whole:
        s = s.replace(whole, new, 1)
        open(p, 'w', encoding='utf-8').write(s)
        done += 1
print('labelled:', done)
# verify on disk
left = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    for m in re.finditer(r'<figcaption([^>]*)>(.*?)</figcaption>', s, re.S):
        cap = m.group(2)
        if 'صورة توضيحية' not in cap and not any(x in cap for x in REAL):
            left += 1
print('remaining:', left)
