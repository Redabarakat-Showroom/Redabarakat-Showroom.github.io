# -*- coding: utf-8 -*-
"""Pre-publish gate: the standing 12-point list (Moataz, 21 Dec 2026).
Run before every push:  python3 _build/gate.py   (exit 1 on any error)
"""
import io, glob, os, re, sys
from collections import Counter

NAME = 'معرض محمد رضا بركات'
PHONE = '0951473569'
# Pool adhesive, pool tile and pool waterproofing ARE in his range (confirmed 21 Dec 2026).
# Only pool building, servicing and pool equipment are out of range.
POOL = ['بناء المسبح', 'بناء مسابح', 'تنفيذ المسبح', 'تنفيذ مسابح', 'نركّب المسابح', 'نبيع المسابح',
        'صيانة المسبح', 'صيانة مسابح', 'غسيل عكسي', 'مضخة مسبح', 'مضخات المسابح', 'مولتيبورت',
        'فلتر مسبح', 'فلاتر المسابح', 'فيترة', 'خدمة المسابح', 'تصميم المسابح']
PRICE = [r'\d+\s*(ل\.?س|ليرة|دولار|\$)', r'سعر\s*[:=]']
PRACTICE = ['نقيس معك', 'نعرض الألواح على حامل', 'نكتب الدرجة على بطاقة', 'نعرض عليك عينات',
            'نساعدك في ترتيب', 'نرشّح لك', 'نعرض عينات']
VARIANTS = {
    'جرانيت': ['غرانيت', 'كرانيت'],
    'بورسلان': ['بورسلين'],
    'سيراميك': ['سراميك'],
    'موزاييك': ['موزيك'],
    'كوبينغ': ['كوبنج'],
    'جبس': ['جبص'],
}
LABELS = ['صورة توضيحية', 'تصميم مقترح من خاماتك', 'من معرض', 'من داخل المعرض', 'قنوات الموردين', 'مخطط']

def pages():
    for f in sorted(glob.glob('*.html')) + sorted(glob.glob('articles/*.html')):
        if f == '404.html' or f.startswith('google'):
            continue
        s = io.open(f, encoding='utf-8').read()
        if 'http-equiv="refresh"' in s:      # redirect stub: no content rules apply
            continue
        yield f, s

errors, warns = [], []
for f, s in pages():
    body = re.sub(r'<script.*?</script>', ' ', s, flags=re.S)
    body = re.sub(r'<footer.*?</footer>', ' ', body, flags=re.S)
    body = re.sub(r'<header.*?</header>', ' ', body, flags=re.S)
    body = re.sub(r'<nav.*?</nav>', ' ', body, flags=re.S)
    text = re.sub(r'<[^>]+>', ' ', body)
    for w in POOL:
        if w in text:
            errors.append((f, 'pool-product', w))
    for pat in PRICE:
        if re.search(pat, text):
            errors.append((f, 'price', pat))
    # every internal link must resolve to a file in the repo: a 404 inside the site is the
    # cheapest defect to miss and the most embarrassing to publish (30 Dec 2026).
    for m in re.finditer(r'(?:href|src)="(/[^"#?]+)"', s):
        u = m.group(1)
        if u.endswith('/'):
            u += 'index.html'
        if not os.path.exists(u.lstrip('/')):
            errors.append((f, 'broken-link', u))
    for primary, vs in VARIANTS.items():
        if primary in text and not any(v in s for v in vs):
            errors.append((f, 'missing-variant', primary))
    for w in PRACTICE:
        if w in text:
            errors.append((f, 'practice-claim', w))
    if NAME not in s:
        errors.append((f, 'missing-name', NAME))
    if PHONE not in re.sub(r'\D', '', s):
        errors.append((f, 'missing-phone', PHONE))
    scripts = [(x.start(), x.end()) for x in re.finditer(r'<script\b.*?</script>', s, re.S)]
    for m in re.finditer(r'(?:\+963[\s-]?)?09\d{2}[\s-]?\d{3}[\s-]?\d{3}', s):
        if any(a <= m.start() < b for a, b in scripts):
            continue
        pre = s[:m.start()]
        if pre.rfind('<') > pre.rfind('>'):        # inside a tag: attribute, not text
            continue
        if 'unicode-bidi:isolate' not in s[max(0, m.start() - 200):m.start()]:
            warns.append((f, 'phone-not-isolated', m.group(0)))
    if 'الدوام' in text and '9:00' not in text:
        warns.append((f, 'hours-missing', 'no 9:00'))
    for cap in re.findall(r'<figcaption>(.*?)</figcaption>', s, re.S):
        c = re.sub(r'<[^>]+>', '', cap).strip()
        if c and not any(k in c for k in LABELS):
            warns.append((f, 'figure-unlabelled', c[:60]))

# Every article in the sitemap must be reachable from /articles.html (owner's rule, 26 Dec 2026).
try:
    _sm = io.open('sitemap.xml', encoding='utf-8').read()
    _art = io.open('articles.html', encoding='utf-8').read()
    for _u in re.findall(r'<loc>([^<]+)</loc>', _sm):
        _path = _u.split('redabarakat-showroom.github.io', 1)[-1]
        if '/articles/' in _path and 'href="%s"' % _path not in _art:
            errors.append(('articles.html', 'article-not-listed', _path))
except IOError:
    pass

n = len(list(pages()))
print('GATE — pages checked:', n)
print('errors:', len(errors))
for e in errors[:40]:
    print('  E', e)
print('warnings:', len(warns), dict(Counter(w[1] for w in warns)))
for w in warns[:10]:
    print('  W', w)
sys.exit(1 if errors else 0)
