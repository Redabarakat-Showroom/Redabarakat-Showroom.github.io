# -*- coding: utf-8 -*-
"""One page per tile — the pilot template.

Nothing here publishes by itself. `render(t, draft=True)` writes a preview with the
unknown facts marked as placeholders; `render(t, draft=False)` refuses to write until
every fact is filled, so a half-known tile can never reach the site.

Usage:
    python3 _build/tile_page.py --draft --out /tmp/drafts   # previews, never published
    python3 _build/tile_page.py --publish                   # writes tiles/*.html
"""
import io, json, os, sys, html as H

BASE = 'https://redabarakat-showroom.github.io'
NAME = 'معرض محمد رضا بركات'
PHONE = '0951 473 569'
PHONE_ISO = '<span dir="ltr" style="unicode-bidi:isolate">0951 473 569</span>'
HOURS = 'السبت إلى الخميس، 9:00 صباحاً حتى 9:00 مساءً'

NAV = ('<header class="hdr" id="hdr"><div class="wrap bar"><a class="brand" href="/"><span class="dot"></span> '
       + NAME + '</a><nav><a href="/">الرئيسية</a><a href="/#aqsam">الأقسام</a>'
       '<a href="/articles.html">مقالات ونصائح</a><a href="/aleppo-ceramic-sanitary-ware.html">دليل المنتجات</a>'
       '</nav></div></header>')

FOOT = ('<footer><div class="wrap">' + NAME + ' — سيراميك وبورسلان وجرانيت وأدوات صحية — باب أنطاكية، حلب<br>'
        'هاتف وواتساب <a href="https://wa.me/963951473569">' + PHONE_ISO + '</a> · '
        '<a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">موقعنا على خرائط جوجل</a> · '
        '<a href="/articles.html">المقالات</a></div></footer>'
        '<div class="mbar" id="mbar"><a class="wa" href="https://wa.me/963951473569">واتساب</a>'
        '<a class="mp" href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع</a></div>'
        '<script src="/site.js" defer></script>')

CTA = ('<div class="cta"><strong>تحب تشوف البلاطة على الطبيعة؟</strong><br>' + NAME + ' في باب أنطاكية، حلب. '
       'الدوام ' + HOURS + '. واتساب: <a href="https://wa.me/963951473569">' + PHONE_ISO + '</a> — '
       '<a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع على الخريطة</a></div>')

DRAFT_BANNER = ('<div style="background:#fff3cd;border:1px solid #e0b64a;border-radius:10px;padding:12px 16px;'
                'margin:16px 0;color:#6b4e00;font-size:15px"><strong>مسودة غير منشورة.</strong> '
                'كل ما هو مظلّل بالأصفر بانتظار تأكيد صاحب المعرض من الكتالوج. لا تُنشر هذه الصفحة قبل ذلك.</div>')

REQUIRED = ('code', 'brand', 'size', 'surface', 'rectified', 'use', 'thickness', 'pairs')


def iso(code):
    """A model code or size inside RTL text: without this the digits reverse (142-180)."""
    return '<span dir="ltr" style="unicode-bidi:isolate">%s</span>' % code


def iso_t(code):
    """Same isolation for plain-text contexts: title, description, structured data."""
    return '\u2066' + str(code) + '\u2069'

# Facts as he gave them on 18 and 21 December. Unknown fields stay None on purpose.
TILES = [
    dict(slug='granito-180-142', code='180-142', brand='جرانيتو', series='180-142',
         size=None, thickness=None, surface=None, rectified=None, use='جدار',
         pairs=['180-142A', '180-142B'],
         note='من ملف جرانيتو، صفحة 78 (كلامه، 18 كانون الأول 2026).'),
    dict(slug='granito-180-142a', code='180-142A', brand='جرانيتو', series='180-142',
         size=None, thickness=None, surface=None, rectified=None, use='جدار',
         pairs=['180-142', '180-142B'],
         note='من ملف جرانيتو، صفحة 78 (كلامه، 18 كانون الأول 2026).'),
    dict(slug='granito-180-142b', code='180-142B', brand='جرانيتو', series='180-142',
         size=None, thickness=None, surface=None, rectified=None, use='جدار',
         pairs=['180-142', '180-142A'],
         note='من ملف جرانيتو، صفحة 78 (كلامه، 18 كانون الأول 2026).'),
    dict(slug='granito-4500-911k', code='4500-911k', brand='جرانيتو', series='4500',
         size=None, thickness=None, surface=None, rectified=None, use='أرضية',
         pairs=['180-142'],
         note='أرضية من ملف جرانيتو (كلامه، 18 كانون الأول 2026).'),
    dict(slug='balqis-893', code='893', brand='بلقيس', series='893',
         size='40×80', thickness=None, surface=None, rectified=None, use=None,
         pairs=[],
         note='بلاطة بلقيس 893 بمقاس 40×80 (كلامه، 21 كانون الأول 2026).'),
]


def ph(value, label):
    """A placeholder that is impossible to miss in a preview and in a diff."""
    if value:
        return H.escape(str(value))
    return ('<span style="background:#fff3cd;border-bottom:1px dashed #b8860b;padding:0 4px">'
            'يُملأ من الكتالوج: ' + label + '</span>')


def spec_table(t, draft):
    rows = [
        ('الماركة', H.escape(t['brand'])),
        ('الكود', iso(H.escape(t['code']))),
        ('المقاس', iso(ph(t['size'], 'المقاس بالسنتيمتر')) if t['size'] else ph(None, 'المقاس بالسنتيمتر')),
        ('السماكة', ph(t['thickness'], 'السماكة بالمليمتر')),
        ('السطح', ph(t['surface'], 'لامع أو مطفي')),
        ('الحواف', ph(t['rectified'], 'معاير أو غير معاير')),
        ('الاستعمال', ph(t['use'], 'أرضية أو جدار أو كلاهما')),
    ]
    out = ['<table class="spec" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:16px">']
    for k, v in rows:
        out.append('<tr><th style="text-align:right;padding:10px 12px;background:#f2f5f8;color:#14304a;border:1px solid #dde4ea;'
                   'width:34%%;font-weight:600">%s</th><td style="padding:10px 12px;border:1px solid #dde4ea;color:#2c3a47">%s</td></tr>'
                   % (k, v))
    out.append('</table>')
    return ''.join(out)


def render(t, draft=True, out_dir='tiles', css='/site.css'):
    missing = [k for k in REQUIRED if not t.get(k)]
    if not draft and missing:
        raise SystemExit('refusing to publish %s: missing %s' % (t['slug'], ', '.join(missing)))

    url = '%s/tiles/%s.html' % (BASE, t['slug'])
    h1 = 'بلاط %s من %s' % (iso(t['code']), t['brand'])
    h1_text = 'بلاط %s من %s' % (iso_t(t['code']), t['brand'])
    title = '%s — المقاس والسطح | %s' % (h1_text, NAME)
    desc = ('بلاط %s من %s: المقاس والسماكة والسطح والاستعمال، وما يُركّب معه من المجموعة نفسها، '
            'واللاصق والفاصل المناسبان — %s، باب أنطاكية، حلب.' % (iso_t(t['code']), t['brand'], NAME))

    pairs = ''
    if t['pairs']:
        pairs = ('<p>من المجموعة نفسها: ' + '، '.join(
            '<a href="/tiles/%s-%s.html">%s</a>' % (t['slug'].split('-')[0], p.lower(), iso(p)) if p != t['code'] else iso(p)
            for p in t['pairs']) + '. البلاط من مجموعة واحدة يُعطي جداراً متطابقاً بلا البحث عن لون قريب.</p>')

    schema = [{
        '@context': 'https://schema.org', '@type': 'Product',
        'name': '%s %s' % (t['brand'], iso_t(t['code'])),
        'sku': iso_t(t['code']),
        'brand': {'@type': 'Brand', 'name': t['brand']},
        'category': 'بلاط',
        'description': desc,
        'url': url,
        'additionalProperty': [
            {'@type': 'PropertyValue', 'name': 'المقاس', 'value': iso_t(t['size']) if t['size'] else ''},
            {'@type': 'PropertyValue', 'name': 'الاستعمال', 'value': t['use'] or ''},
        ],
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'الرئيسية', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'السيراميك والجرانيت', 'item': BASE + '/siramik-wa-ghranit.html'},
            {'@type': 'ListItem', 'position': 3, 'name': h1_text, 'item': url},
        ],
    }]

    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s">'
            '<meta name="robots" content="%s">'
            '<meta property="og:type" content="product"><meta property="og:locale" content="ar_SY">'
            '<meta property="og:site_name" content="%s">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:url" content="%s">'
            '<link rel="stylesheet" href="%s">%s</head><body>'
            % (title, desc, url, 'noindex, nofollow' if draft else 'index, follow', NAME,
               title, desc, url, css,
               ''.join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schema)))

    hero = ('<div class="hero"><div class="wrap in"><div class="crumb"><a href="/">الرئيسية</a> › '
            '<a href="/siramik-wa-ghranit.html">السيراميك والجرانيت</a> › %s</div>'
            '<h1>%s</h1><p class="lead">%s</p></div></div>' % (H.escape(t['brand']), h1,
            'بلاطة من مجموعة %s. كل ما تحته مكتوب من الكتالوج لا من الذاكرة، وما لم يُؤكَّد بعد مكتوب صريحاً أنه غير مؤكد.' % iso(t['series'])))

    body = (DRAFT_BANNER if draft else '') + spec_table(t, draft) + '''
<h2 class="rv">1. أين يُستخدم</h2>
<p>%s. %s</p>
<h2 class="rv">2. ما يُركّب معه</h2>
%s
<h2 class="rv">3. اللاصق والفاصل</h2>
<p>البلاط قليل الامتصاص يحتاج لاصقاً محسّناً حسب EN 12004: C2TE على الأقل، وS1 إذا كان السطح يتحرك. والفاصل يُحسم بالمعايرة: 2 مم للمعاير، و3 مم وأكثر لغير المعاير.</p>
<h2 class="rv">4. قبل أن تطلب</h2>
<p>اسأل عن رقم الدفعة والكالبر واطلب كتابتهما على الفاتورة، واطلب الكمية كاملة مع الهدر في دفعة واحدة: 10٪ للتركيب المستقيم و15٪ للمائل. <a href="/articles/hisab-kammiyat-alsiramik.html">حساب الكمية</a> مشروح بالأرقام في مقال مستقل.</p>
''' % (ph(t['use'], 'الاستعمال') + ' حسب الكتالوج' if t['use'] else 'يُملأ من الكتالوج: أرضية أو جدار',
       'المقاس يحدد عدد البلاطات في المتر، وهو ما يُحسب منه الكرتون: <a href="/articles/maqasat-wa-samakat-alsiramik.html">مقاسات السيراميك وسماكته</a>.',
       pairs or '<p>لا تُذكر هنا مجموعة مطابقة حتى يؤكدها الكتالوج.</p>')

    main = ('<main><div class="wrap"><a class="hubb" href="/siramik-wa-ghranit.html">صفحة القسم: السيراميك والجرانيت ←</a>'
            + body + CTA + '<div class="secnav"><h2 class="rv">روابط تفيدك</h2>'
            '<a href="/marakat-siramik-wa-adawat-sihhiya-halab.html">الماركات التي نتعامل بها</a>'
            '<a href="/articles/sual-lasiq-kabir.html">أي لاصق للبلاط الكبير</a>'
            '<a href="/articles/anwa-al-robat-wa-ard-alfasil.html">الروبة وعرض الفاصل</a></div></div></main>')

    html = head + NAV + hero + main + FOOT + '</body></html>'
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, t['slug'] + '.html')
    io.open(path, 'w', encoding='utf-8').write(html)
    return path


if __name__ == '__main__':
    draft = '--draft' in sys.argv
    out = '/tmp/drafts'
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]
    if '--publish' in sys.argv:
        draft, out = False, 'tiles'
    for t in TILES:
        print('wrote', render(t, draft=draft, out_dir=out,
                             css='/site.css' if not draft else '/downloads/site/site.css'))
