import re, json, os, datetime, html as H

BASE = 'https://redabarakat-showroom.github.io'
TODAY = '2026-12-20'
DATA = json.load(open('_build/data.json', encoding='utf-8'))
HUBS = DATA['hubs']
NEW = json.load(open('_build/new.json', encoding='utf-8')) if os.path.exists('_build/new.json') else []
for extra in ('_build/new2.json', '_build/new3.json', '_build/new4.json', '_build/new5.json'):
    if os.path.exists(extra):
        NEW = NEW + json.load(open(extra, encoding='utf-8'))

SECTIONS = [
 ('hub-siramik-wa-ghranit', 'siramik'),
 ('hub-ghranit', 'ghranit'),
 ('hub-adawat-sihhiya', 'adawat'),
 ('hub-khallatat-wa-saybat-dush', 'khallatat'),
 ('hub-khallatat-makhfiya', 'makhfiya'),
 ('hub-bikadush', 'bikadush'),
 ('hub-ahwad-almatabikh', 'ahwad'),
 ('hub-khazan-wa-maghasil-alhammam', 'khazan'),
 ('hub-maghasil-alteb', 'maghasil'),
 ('hub-maraya', 'maraya'),
 ('hub-iksaswarat', 'iksaswarat'),
 ('hub-afran-wa-butughaz-wa-filtar', 'afran'),
 ('hub-lawasiq-wa-robat', 'lawasiq'),
 ('hub-masabih', 'masabih'),
 ('hub-awazil', 'awazil'),
]

NEW_HUBS = {
 'hub-ghranit': dict(
   title='مقالات الغرانيت والمجالي | معرض محمد رضا بركات',
   desc='الغرانيت للمطابخ والأدراج والأرضيات في حلب: الأنواع والسماكة والتشطيب والعناية، وأسئلة يجيب عنها المعرض.',
   hero_webp='/granite-surface.webp',
   hero_jpg='/granite-surface.jpg',
   hero_alt='لوح غرانيت مصقول على قاعدة مطبخ في معرض محمد رضا بركات',
   lead='الغرانيت حجر طبيعي يُقصّ على القياس: هنا ما يسأل عنه الزبون قبل اختيار اللوح.',
   section_page='/ghranit.html', section_label='الغرانيت والمجالي', articles=[]),
 'hub-masabih': dict(
   title='مقالات المسابح | معرض محمد رضا بركات',
   desc='بناء المسبح وبلاطه وعزله والفيترة وكيمياء الماء: مقالات عملية لمسابح المنازل في حلب.',
   hero_webp='/pool-tiles-mosaic-waterline.webp',
   hero_jpg='/pool-tiles-mosaic-waterline.jpg',
   hero_alt='موزاييك مسبح وخط الماء بتدرّج أزرق',
   lead='المسبح يُبنى بترتيب لا يقبل الاختصار: هنا ما يهم قبل الحفر وبعد أول صيف.',
   section_page='/masabih.html', section_label='المسابح', articles=[]),
 'hub-awazil': dict(
   title='مقالات العوازل | معرض محمد رضا بركات',
   desc='العزل المائي والحراري للحمامات والأسطح: الأغشية والإسمنتي وXPS وEPS والصوف الصخري، بخطوات وأرقام.',
   hero_webp='/xps-insulation-boards.webp',
   hero_jpg='/xps-insulation-boards.jpg',
   hero_alt='ألواح عزل XPS زرقاء على سطح خرساني',
   lead='العزل يُقاس بالسنين: نوع المادة وترتيب الطبقات هما الفرق بين جفاف وتسرّب.',
   section_page='/awazil.html', section_label='العوازل', articles=[]),
}

NAV = '<header class="hdr" id="hdr"><div class="wrap bar"><a class="brand" href="/"><span class="dot"></span> معرض محمد رضا بركات</a><nav><a href="/">الرئيسية</a><a href="/#aqsam">الأقسام</a><a href="/articles.html">مقالات ونصائح</a><a href="/aleppo-ceramic-sanitary-ware.html">دليل المنتجات</a></nav></div></header>'
FOOT = ('<footer><div class="wrap">معرض محمد رضا بركات — سيراميك وبورسلان وغرانيت وأدوات صحية — باب أنطاكية، حلب<br>'
        'هاتف وواتساب <a href="https://wa.me/963951473569">0951473569</a> · '
        '<a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">موقعنا على خرائط جوجل</a> · '
        '<a href="/articles.html">المقالات</a></div></footer>'
        '<div class="mbar" id="mbar"><a class="wa" href="https://wa.me/963951473569">واتساب</a>'
        '<a class="mp" href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع</a></div>'
        '<script src="/site.js" defer></script>')
CTA = ('<div class="cta"><strong>تحب تشوف العينات على الطبيعة؟</strong><br>معرض محمد رضا بركات في باب أنطاكية، حلب. '
       'الدوام من السبت إلى الخميس 9:00 صباحاً حتى 9:00 مساءً. واتساب: '
       '<a href="https://wa.me/963951473569">0951473569</a> — '
       '<a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع على الخريطة</a></div>')

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def article_url(slug):
    return f'{BASE}/articles/{slug}.html'

def hub_meta(key):
    if key in HUBS:
        return HUBS[key]
    return NEW_HUBS[key]

def render_article(a):
    slug = a['slug']; url = article_url(slug)
    body = open('_build/bodies/%s.html' % slug, encoding='utf-8').read().strip()
    faqs = json.load(open('_build/faqs/%s.json' % slug, encoding='utf-8'))
    hub = hub_meta(a['hub'])
    h1 = a['title']
    desc = a['desc']
    hero_jpg = a['hero'][0]; hero_alt = a['hero'][1]; hero_cap = a['hero'][2]
    webp = hero_jpg.rsplit('.', 1)[0] + '.webp'
    faq_html = '<h2 class="rv">أسئلة شائعة</h2>' + ''.join(
        '<h3>%s</h3><p>%s</p>' % (H.escape(q['q']), H.escape(q['a'])) for q in faqs)
    rel = ''.join('<a href="/articles/%s.html">%s<span class="k">%s</span></a>' % (r[0], r[1], r[2]) for r in a['related'])
    if a.get('guide'):
        rel += '<a href="/%s.html">%s<span class="k">صفحة الشراء</span></a>' % (a['guide'][0], a['guide'][1])
    sec_block = ('<div class="cta"><strong>هذا المقال يخدم قسم «%s» في المعرض.</strong><br>'
                 'صفحة القسم فيها المنتجات والماركات المتوفرة اليوم: '
                 '<a href="%s">%s</a></div>' % (hub['section_label'], hub['section_page'], hub['section_label']))
    schema = [{
        '@context': 'https://schema.org', '@type': 'Article',
        'headline': h1, 'description': desc, 'inLanguage': 'ar',
        'mainEntityOfPage': url, 'url': url,
        'image': [BASE + hero_jpg],
        'datePublished': TODAY, 'dateModified': TODAY,
        'articleSection': hub['section_label'],
        'keywords': a['keyword'],
        'author': {'@type': 'Organization', 'name': 'معرض محمد رضا بركات'},
        'publisher': {'@type': 'Organization', 'name': 'معرض محمد رضا بركات', 'url': BASE + '/',
                      'logo': {'@type': 'ImageObject', 'url': BASE + '/logo-emblem-transparent.png'}},
        'about': {'@id': BASE + '/#business'},
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'الرئيسية', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'المقالات', 'item': BASE + '/articles.html'},
            {'@type': 'ListItem', 'position': 3, 'name': hub['section_label'], 'item': BASE + '/' + a['hub'].replace('hub-', '') + '.html'},
            {'@type': 'ListItem', 'position': 4, 'name': h1, 'item': url},
        ]
    }, {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q['q'],
                        'acceptedAnswer': {'@type': 'Answer', 'text': q['a']}} for q in faqs]
    }]
    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{h1} | معرض محمد رضا بركات</title>'
            f'<meta name="description" content="{desc}">'
            f'<link rel="canonical" href="{url}">'
            '<meta name="robots" content="index, follow, max-image-preview:large">'
            '<meta property="og:type" content="article"><meta property="og:locale" content="ar_SY">'
            '<meta property="og:site_name" content="معرض محمد رضا بركات">'
            f'<meta property="og:title" content="{h1}"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{hero_jpg}">'
            '<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{h1}"><meta name="twitter:description" content="{desc}">'
            f'<meta name="twitter:image" content="{BASE}{hero_jpg}">'
            '<link rel="stylesheet" href="/site.css">' + ''.join(ld(s) for s in schema) + '</head><body>')
    hero = ('<div class="hero"><picture><source srcset="%s" type="image/webp">'
            '<img src="%s" alt="%s" width="1200" height="800" fetchpriority="high" decoding="async"></picture>'
            '<div class="wrap in"><div class="crumb"><a href="/">الرئيسية</a> › <a href="/articles.html">المقالات</a> › '
            '<a href="%s">%s</a></div><h1>%s</h1><p class="lead">%s</p></div></div>'
            % (webp, hero_jpg, hero_alt, hub['section_page'], hub['section_label'], h1, a['lead']))
    main = ('<main><div class="wrap"><a class="hubb" href="%s">صفحة القسم: %s ←</a>%s'
            '<div class="note">%s</div>%s'
            '<h2 class="rv">مقالات ذات صلة</h2><div class="rel rv">%s</div>%s'
            '<p><a href="/articles.html">&larr; كل المقالات والنصائح</a> · <a href="%s">%s</a></p>'
            '</div></main>' % (hub['section_page'], hub['section_label'], body, a['note'], CTA, rel, sec_block,
                               hub['section_page'], hub['section_label']))
    out = head + NAV + hero + main + FOOT + '</body></html>'
    open('articles/%s.html' % slug, 'w', encoding='utf-8').write(out)
    return slug

def section_articles(key):
    hub = hub_meta(key)
    arts = list(hub['articles'])
    for a in NEW:
        if a['hub'] == key:
            arts.append(dict(href='/articles/%s.html' % a['slug'], title=a['title'], sub=a['sub']))
    return arts

def render_hub(key):
    hub = hub_meta(key)
    arts = section_articles(key)
    url = f'{BASE}/articles/{key}.html'
    rel = ''.join('<a href="%s">%s<span class="k">%s</span></a>' % (x['href'], x['title'], x['sub']) for x in arts)
    others = [k for k, _ in SECTIONS if k != key]
    secnav = '<div class="secnav"><h2 class="rv">مقالات أقسام أخرى</h2>' + ''.join(
        '<a href="/articles/%s.html">مقالات %s</a>' % (k, hub_meta(k)['section_label']) for k in others[:6]) + '</div>'
    schema = [{
        '@context': 'https://schema.org', '@type': 'CollectionPage', 'name': hub['title'].split('|')[0].strip(),
        'description': hub['desc'], 'inLanguage': 'ar', 'url': url,
        'isPartOf': {'@id': BASE + '/#business'},
        'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(arts),
                       'itemListElement': [{'@type': 'ListItem', 'position': i + 1,
                                            'url': BASE + x['href'], 'name': x['title']} for i, x in enumerate(arts)]}
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'الرئيسية', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'المقالات', 'item': BASE + '/articles.html'},
            {'@type': 'ListItem', 'position': 3, 'name': hub['title'].split('|')[0].strip(), 'item': url},
        ]
    }]
    hero = ''
    if hub['hero_jpg']:
        hero = ('<div class="hero"><picture><source srcset="%s" type="image/webp"><img src="%s" alt="%s" width="1200" height="800" '
                'fetchpriority="high" decoding="async"></picture>' % (hub['hero_webp'], hub['hero_jpg'], hub['hero_alt']))
    else:
        hero = '<div class="hero">'
    hero += ('<div class="wrap in"><div class="crumb"><a href="/">الرئيسية</a> › <a href="/articles.html">المقالات</a> › '
             '%s</div><h1>%s</h1><p class="lead">%s</p></div></div>' % (hub['section_label'], hub['title'].split('|')[0].strip(), hub['lead']))
    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{hub["title"]}</title><meta name="description" content="{hub["desc"]}">'
            f'<link rel="canonical" href="{url}"><meta name="robots" content="index, follow">'
            '<meta property="og:type" content="website"><meta property="og:locale" content="ar_SY">'
            '<meta property="og:site_name" content="معرض محمد رضا بركات">'
            f'<meta property="og:title" content="{hub["title"]}"><meta property="og:description" content="{hub["desc"]}">'
            f'<meta property="og:url" content="{url}">'
            + (f'<meta property="og:image" content="{BASE}{hub["hero_jpg"]}"><meta name="twitter:card" content="summary_large_image">'
               f'<meta name="twitter:image" content="{BASE}{hub["hero_jpg"]}">' if hub['hero_jpg'] else '')
            + '<link rel="stylesheet" href="/site.css">' + ''.join(ld(s) for s in schema) + '</head><body>')
    body = ('<main><div class="wrap"><a class="hubb" href="%s">صفحة القسم: %s ←</a>'
            '<div class="rel rv">%s</div>' % (hub['section_page'], hub['section_label'], rel)
            + CTA + secnav + '</div></main>')
    open('articles/%s.html' % key, 'w', encoding='utf-8').write(head + NAV + hero + body + FOOT + '</body></html>')

def render_articles_page():
    cards = []
    lists = []
    total = 0
    for key, _ in SECTIONS:
        hub = hub_meta(key)
        arts = section_articles(key)
        total += len(arts)
        cards.append('<article class="card"><h3><a href="/articles/%s.html">%s</a></h3><p>%s</p>'
                     '<a href="/articles/%s.html">%d مقال ←</a></article>' % (key, hub['section_label'], hub['desc'], key, len(arts)))
        lists.append('<h3 class="rv"><a href="/articles/%s.html">%s</a></h3><ul>%s</ul>' % (
            key, hub['section_label'],
            ''.join('<li><a href="%s">%s</a></li>' % (x['href'], x['title']) for x in arts)))
    desc = ('%d مقالاً عربياً عملياً عن السيراميك والبورسلان والغرانيت والأدوات الصحية والخلاطات والدش والمسابح والعوازل، '
            'من معرض محمد رضا بركات في باب أنطاكية، حلب.' % total)
    url = BASE + '/articles.html'
    schema = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'مقالات ونصائح - معرض محمد رضا بركات',
               'inLanguage': 'ar', 'url': url, 'isPartOf': {'@id': BASE + '/#business'}}]
    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>مقالات ونصائح عن السيراميك والأدوات الصحية | معرض محمد رضا بركات</title>'
            f'<meta name="description" content="{desc}">'
            f'<link rel="canonical" href="{url}"><meta name="robots" content="index, follow, max-image-preview:large">'
            '<meta property="og:type" content="website"><meta property="og:locale" content="ar_AR">'
            '<meta property="og:title" content="مقالات ونصائح عن السيراميك والأدوات الصحية">'
            f'<meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">'
            '<link rel="stylesheet" href="/site.css">' + ''.join(ld(s) for s in schema) + '</head><body>')
    hero = ('<div class="hero"><div class="wrap in"><h1>مقالات ونصائح</h1>'
            '<p class="lead">معلومات عملية عن السيراميك والبورسلان والغرانيت والأدوات الصحية، مكتوبة لمن يجهّز بيته في حلب ويحتاج أن يفهم قبل أن يشتري.</p></div></div>')
    main = ('<main><div class="wrap"><p class="lead">اختر القسم الذي يهمك، فتجد فيه كل ما كتبناه عنه. كل مقال يقودك في النهاية إلى صفحة القسم في المعرض.</p>'
            '<h2 class="sec">مقالات حسب القسم</h2><div class="grid">%s</div>'
            '<h2 class="sec">المقالات داخل أقسامها</h2>%s</div></main>' % (''.join(cards), ''.join(lists)))
    open('articles.html', 'w', encoding='utf-8').write(head + NAV + hero + main + FOOT + '</body></html>')

SKIP_SITEMAP = {'404.html'}

def _lastmod(path):
    try:
        import subprocess
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', path],
                             capture_output=True, text=True).stdout.strip()
        return out or TODAY
    except Exception:
        return TODAY

def render_sitemaps():
    urls = []
    for f in sorted(os.listdir('.')):
        if f.endswith('.html') and f not in SKIP_SITEMAP and not f.startswith('google'):
            urls.append((f, '0.9' if f != 'index.html' else '1.0', 'weekly'))
    for f in sorted(os.listdir('articles')):
        if f.endswith('.html'):
            urls.append(('articles/' + f, '0.8', 'monthly'))
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, p, c in urls:
        loc = BASE + '/' if u == 'index.html' else f'{BASE}/{u}'
        xml += f'<url><loc>{loc}</loc><lastmod>{_lastmod(u)}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n'
    xml += '</urlset>\n'
    for name in ('sitemap.xml', 'sitemap-all.xml'):
        open(name, 'w', encoding='utf-8').write(xml)
    return len(urls)

if __name__ == '__main__':
    for a in NEW:
        render_article(a)
    for key, _ in SECTIONS:
        render_hub(key)
    render_articles_page()
    n = render_sitemaps()
    print('articles:', len(NEW), 'hubs:', len(SECTIONS), 'sitemap urls:', n)
