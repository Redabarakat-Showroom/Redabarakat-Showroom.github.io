import re, json, os, glob, datetime, zlib, html as H

BASE = 'https://redabarakat-showroom.github.io'
TODAY = '2026-12-20'
DATA = json.load(open('_build/data.json', encoding='utf-8'))
HUBS = DATA['hubs']
NEW = json.load(open('_build/new.json', encoding='utf-8')) if os.path.exists('_build/new.json') else []
for extra in sorted(x for x in glob.glob('_build/new[0-9]*.json')):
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
 ('hub-awazil', 'awazil'),
 ('hub-masabih', 'masabih'),
]

NEW_HUBS = {
 'hub-ghranit': dict(
   title='مقالات الجرانيت والمجالي: غرانيت وكرانيت',
   desc='الجرانيت للمطابخ والأدراج والأرضيات في حلب: الأنواع والسماكة والتشطيب والعناية، وأسئلة يجيب عنها المعرض.',
   hero_webp='/granite-surface.webp',
   hero_jpg='/granite-surface.jpg',
   hero_alt='لوح جرانيت مصقول على قاعدة مطبخ في معرض محمد رضا بركات',
   lead='الجرانيت حجر طبيعي يُقصّ على القياس: هنا ما يسأل عنه الزبون قبل اختيار اللوح.',
   section_page='/ghranit.html', section_label='الجرانيت والمجالي', articles=[]),

 'hub-awazil': dict(
   title='مقالات العوازل',
   desc='العزل المائي والحراري للحمامات والأسطح: الأغشية والإسمنتي وXPS وEPS والصوف الصخري، بخطوات وأرقام.',
   hero_webp='/xps-insulation-boards.webp',
   hero_jpg='/xps-insulation-boards.jpg',
   hero_alt='ألواح عزل XPS زرقاء على سطح خرساني',
   lead='العزل يُقاس بالسنين: نوع المادة وترتيب الطبقات هما الفرق بين جفاف وتسرّب.',
   section_page='/awazil.html', section_label='العوازل', articles=[]),
}

NAV = '<header class="hdr" id="hdr"><div class="wrap bar"><a class="brand" href="/"><span class="dot"></span> معرض محمد رضا بركات</a><nav><a href="/">الرئيسية</a><a href="/#aqsam">الأقسام</a><a href="/articles.html">مقالات ونصائح</a><a href="/aleppo-ceramic-sanitary-ware.html">دليل المنتجات</a></nav></div></header>'
FOOT = ('<footer><div class="wrap"><a href="/maarad-muhammad-rida-barakat.html">معرض محمد رضا بركات</a> — سيراميك وبورسلان وجرانيت وأدوات صحية — باب أنطاكية، حلب<br>'
        'هاتف وواتساب <a href="https://wa.me/963951473569"><span dir="ltr" style="unicode-bidi:isolate">0951 473 569</span></a> · '
        '<a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">موقعنا على خرائط جوجل</a> · '
        '<a href="/articles.html">المقالات</a> · '
        '<a class="ig" href="https://www.instagram.com/redabarakat_showroom/" rel="noopener" '
        'aria-label="انستغرام معرض محمد رضا بركات"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" aria-hidden="true" style="vertical-align:-2px">'
        '<rect x="2.5" y="2.5" width="19" height="19" rx="5"/><circle cx="12" cy="12" r="4.2"/>'
        '<circle cx="17.6" cy="6.4" r="1.1" fill="currentColor" stroke="none"/></svg> انستغرام</a>'
        '</div></footer>'
        '<div class="mbar" id="mbar"><a class="wa" href="https://wa.me/963951473569">واتساب</a>'
        '<a class="mp" href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع</a></div>'
        '<script src="/site.js" defer></script>')
CTA = ('<div class="cta"><strong>تحب تشوف العينات على الطبيعة؟</strong><br>معرض محمد رضا بركات في باب أنطاكية، حلب. '
       'الدوام من السبت إلى الخميس 9:00 صباحاً حتى 9:00 مساءً. واتساب: '
       '<a href="https://wa.me/963951473569"><span dir="ltr" style="unicode-bidi:isolate">0951 473 569</span></a> — '
       '<a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع على الخريطة</a></div>')

# --- spelling variants: the owner's rule (28 Dec 2026). The reader must never see a note
# about spelling. Each spelling is written in turn, inside the page's own headings, paragraphs,
# FAQs and image text, with no announcement anywhere. The choice is counted per page, so a page
# that names a term three times shows it three ways, and one that names it once puts the other
# spelling beside it in brackets. Pure function of the page and its salt: a rebuild never drifts.
VARIANTS = {
    'جرانيت': ['غرانيت', 'كرانيت'],
    'بورسلان': ['بورسلين'],
    'سيراميك': ['سراميك'],
    'موزاييك': ['موزيك'],
    'كوبينغ': ['كوبنج'],
    'جبس': ['جبص'],
}
_AR = '\u0621-\u064A'
PREFIX = 'وال|بال|كال|فال|ولل|لل|ال|و|ف|ب|ل|ك'
SUFFIX = 'يات|ية|ياً|ين|ات|ها|هم|هن|نا|كم|ك|ه|ي'
TASHKEEL = '[\u064B-\u0652]*'
MARK = '<!--sv2-->'
SKIP = ('h1', 'title', 'nav', 'script', 'style')
VOID = ('img', 'br', 'hr', 'meta', 'link', 'source', 'input', 'area', 'col')

def _plain(h):
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S)
    h = re.sub(r'<footer.*?</footer>', ' ', h, flags=re.S)
    h = re.sub(r'<header.*?</header>', ' ', h, flags=re.S)
    h = re.sub(r'<nav.*?</nav>', ' ', h, flags=re.S)
    return re.sub(r'<[^>]+>', ' ', h)

def _bare(pre):
    """Drop a conjunction from the prefix: والجرانيت (الغرانيت), not (والغرانيت)."""
    return pre[1:] if pre[:1] in ('و', 'ف') else pre

def _word_re(w):
    """A term with any Arabic prefix and any common suffix: الجرانيت، والجرانيتي، بالبورسلان."""
    return re.compile(r'(?<![' + _AR + r'])((?:' + PREFIX + r')?)' + re.escape(w)
                      + r'((?:' + SUFFIX + r')?)' + TASHKEEL + r'(?![' + _AR + r'])')

_PLAN = {}

def _pick(primary, vs, occ, salt):
    """occ: [(node, start, end, pre, suf)] in reading order -> [(node, start, end, replacement)].
    The page plan decides: a term the page names once gets the other spelling in brackets beside
    it, a term it names twice gets the second in the other spelling, a term it names three times
    or more is written in turns."""
    out, n = [], len(occ)
    mode = _PLAN.get(primary, 'cycle')
    for j, (node, a, b, pre, suf) in enumerate(occ):
        rep = None
        if mode == 'bracket':
            if j == 0:
                rep = pre + primary + suf + ' (' + _bare(pre) + vs[0] + suf + ')'
        elif mode == 'second':
            if j == 1:
                rep = pre + vs[0] + suf
        else:
            k = (j + salt) % 3
            if k == 0:
                rep = pre + vs[0] + suf
            elif k == 2 and len(vs) > 1:
                rep = pre + vs[(1 + j // 3) % len(vs)] + suf
        if rep is not None:
            out.append((node, a, b, rep))
    return out

def _apply(nodes, edits):
    for node, a, b, rep in sorted(edits, key=lambda x: (x[0], -x[1])):
        t = nodes[node]
        nodes[node] = t[:a] + rep + t[b:]

def vary_string(text, salt=0):
    """A standalone string (an alt text, a FAQ sentence): same rule, counted within the string."""
    nodes = [text]
    for primary, vs in VARIANTS.items():
        if primary not in _PLAN:
            continue
        occ = [(0, m.start(), m.end(), m.group(1) or '', m.group(2) or '')
               for m in _word_re(primary).finditer(nodes[0])]
        if occ:
            _apply(nodes, _pick(primary, vs, occ, salt))
    return nodes[0]

def _split(region):
    """Return (parts, text-node indexes) for an HTML fragment, honouring the skip list."""
    parts = re.split(r'(<[^>]*>)', region)
    stack, nodes = [], []
    for i, piece in enumerate(parts):
        if piece.startswith('<'):
            m = re.match(r'</?\s*([a-zA-Z0-9]+)', piece)
            if m:
                tag = m.group(1).lower()
                if piece.startswith('</'):
                    if tag in stack:
                        stack.reverse(); stack.remove(tag); stack.reverse()
                elif tag not in VOID and not piece.rstrip().endswith('/>'):
                    stack.append(tag)
                if tag == 'img':
                    am = re.search(r'alt="([^"]*)"', piece)
                    if am and not any(t in stack for t in SKIP):
                        new = vary_string(am.group(1), _SALT[0])
                        if new != am.group(1):
                            parts[i] = piece[:am.start(1)] + new + piece[am.end(1):]
            continue
        if piece.strip() and not any(t in stack for t in SKIP):
            nodes.append(i)
    return parts, nodes

def _vary_text(region):
    """Count each term across the whole fragment, then write the spellings in turn."""
    parts, nodes = _split(region)
    for primary, vs in VARIANTS.items():
        if primary not in _PLAN:
            continue
        occ = []
        for i in nodes:
            for m in _word_re(primary).finditer(parts[i]):
                occ.append((i, m.start(), m.end(), m.group(1) or '', m.group(2) or ''))
        if occ:
            edits = _pick(primary, vs, occ, _SALT[0])
            for node, a, b, rep in sorted(edits, key=lambda x: (x[0], -x[1])):
                parts[node] = parts[node][:a] + rep + parts[node][b:]
    return ''.join(parts)

def _faq_span(h):
    m = re.search(r'<h2[^>]*>\s*أسئلة شائعة\s*</h2>', h)
    if not m:
        return None
    start = m.end()
    nxt = re.search(r'<h2[^>]*>', h[start:])
    return start, (start + nxt.start() if nxt else len(h))

def _vary_faq(h):
    """FAQ text is mirrored in the FAQPage JSON-LD, so the visible sentence and every copy of
    the same sentence (the structured data included) change together."""
    sp = _faq_span(h)
    if not sp:
        return h
    start, end = sp
    seg = h[start:end]
    pairs = []
    def rep(mm):
        inner = mm.group(2)
        if '<' in inner:
            return mm.group(0)
        new = vary_string(inner, _SALT[0])
        if new == inner:
            return mm.group(0)
        pairs.append((inner, new))
        return mm.group(1) + new + mm.group(3)
    seg = re.sub(r'(<(?:h3|p|li)[^>]*>)([^<]*)(</(?:h3|p|li)>)', rep, seg)
    h = h[:start] + seg + h[end:]
    for old, new in pairs:
        h = h.replace(old, new)
    return h

def _main_span(h):
    m = re.search(r'<main[^>]*>', h)
    if not m:
        return None
    a = m.end()
    b = h.find('</main>', a)
    return a, (b if b > 0 else len(h))

_SALT = [0]

def _ensure_variant(h):
    """Safety net: if the visible text still shows one spelling only, put the other one beside
    it, in place, in the first plain sentence that carries the term."""
    for primary, vs in VARIANTS.items():
        sp = _main_span(h)
        if not sp:
            return h
        a, b = sp
        region = h[a:b]
        if not _word_re(primary).search(re.sub(r'<[^>]+>', ' ', region)):
            continue
        if any(v in region for v in vs):
            continue
        parts, nodes = _split(region)
        for i in nodes:
            m = _word_re(primary).search(parts[i])
            if m:
                pre, suf = m.group(1) or '', m.group(2) or ''
                parts[i] = (parts[i][:m.start()] + pre + primary + suf
                            + ' (' + _bare(pre) + vs[0] + suf + ')' + parts[i][m.end():])
                break
        h = h[:a] + ''.join(parts) + h[b:]
    return h

def desc_variants(desc, scope):
    """Meta description carries the other spelling in place, never a note about spelling."""
    for primary, vs in VARIANTS.items():
        if primary in desc and not any(v in desc for v in vs):
            new = desc.replace(primary, vs[0], 1)
            if len(new) <= 168:
                desc = new
    return desc

def alt_variant(alt):
    for primary, vs in VARIANTS.items():
        if primary in alt and not any(v in alt for v in vs):
            return alt.replace(primary, '%s (%s)' % (primary, vs[0]), 1)
    return alt

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

OG_DEFAULT = '/showroom-aisle-og.jpg'

def og_variant(src):
    """1200x630 share image for a site photo (generated by _build/fix_og.py)."""
    if not src:
        return OG_DEFAULT
    p = '/' + src.lstrip('/')
    stem = os.path.splitext(os.path.basename(p))[0]
    base = re.sub(r'(-og)+$', '', stem) or stem
    cand = '/' + base + '-og.jpg'
    if os.path.exists('.' + cand):
        return cand
    return p

def og_tags(img, alt):
    return ('<meta property="og:image" content="' + BASE + img + '">'
            '<meta property="og:image:width" content="1200">'
            '<meta property="og:image:height" content="630">'
            '<meta property="og:image:alt" content="' + alt + '">'
            '<meta name="twitter:image" content="' + BASE + img + '">')

def article_url(slug):
    return f'{BASE}/articles/{slug}.html'

def hub_meta(key):
    if key in HUBS:
        return HUBS[key]
    return NEW_HUBS[key]

def render_article(a):
    slug = a['slug']; url = article_url(slug)
    body = open('_build/bodies/%s.html' % slug, encoding='utf-8').read().strip()
    body = body
    faqs = json.load(open('_build/faqs/%s.json' % slug, encoding='utf-8'))
    hub = hub_meta(a['hub'])
    h1 = a['title']
    desc = desc_variants(a['desc'], a['desc'] + ' ' + a['title'] + ' ' + a['lead'] + ' ' + body)
    hero_jpg = a['hero'][0]
    if not hero_jpg.startswith('/'):
        hero_jpg = '/' + hero_jpg
    hero_alt = alt_variant(a['hero'][1]); hero_cap = a['hero'][2]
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
    ttl = h1 if len(h1) + 22 > 60 else h1 + ' | معرض محمد رضا بركات'
    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{ttl}</title>'
            f'<meta name="description" content="{desc}">'
            f'<link rel="canonical" href="{url}">'
            '<meta name="robots" content="index, follow, max-image-preview:large">'
            '<meta property="og:type" content="article"><meta property="og:locale" content="ar_SY">'
            '<meta property="og:site_name" content="معرض محمد رضا بركات">'
            f'<meta property="og:title" content="{h1}"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{url}">'
            + og_tags(og_variant(hero_jpg), H.escape(h1)) +
            '<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{h1}"><meta name="twitter:description" content="{desc}">'
            '<link rel="stylesheet" href="/site.css">' + ''.join(ld(s) for s in schema) + '</head><body>')
    hero = ('<div class="hero"><picture><source srcset="%s" type="image/webp">'
            '<img src="%s" alt="%s" width="1200" height="800" fetchpriority="high" decoding="async"></picture>'
            '<div class="wrap in"><div class="crumb"><a href="/">الرئيسية</a> › <a href="/articles.html">المقالات</a> › '
            '<a href="%s">%s</a></div><h1>%s</h1><p class="lead">%s</p></div></div>'
            % (webp, hero_jpg, hero_alt, hub['section_page'], hub['section_label'], h1, a['lead']))
    main = ('<main><div class="wrap"><a class="hubb" href="%s">صفحة القسم: %s ←</a>%s'
            '<div class="note">%s</div>%s%s'
            '<h2 class="rv">مقالات ذات صلة</h2><div class="rel rv">%s</div>%s'
            '<p><a href="/articles.html">&larr; كل المقالات والنصائح</a> · <a href="%s">%s</a></p>'
            '</div></main>' % (hub['section_page'], hub['section_label'], body, a['note'], CTA, faq_html, rel, sec_block,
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
    _hb = '_build/hubbodies/%s.html' % key
    _hbtext = _plain(open(_hb, encoding='utf-8').read()) if os.path.exists(_hb) else ''
    hub = dict(hub)
    hub['desc'] = desc_variants(hub['desc'], hub['desc'] + ' ' + hub['title'] + ' ' + hub['lead'] + ' ' + _hbtext)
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
            + og_tags(og_variant(hub['hero_jpg']), H.escape(hub['title'].split('|')[0].strip()))
            + '<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{hub["title"]}">'
            f'<meta name="twitter:description" content="{hub["desc"]}">'
            + '<link rel="stylesheet" href="/site.css">' + ''.join(ld(s) for s in schema) + '</head><body>')
    hb = '_build/hubbodies/%s.html' % key
    hubbody = open(hb, encoding='utf-8').read().strip() if os.path.exists(hb) else ''
    hubbody = hubbody
    body = ('<main><div class="wrap"><a class="hubb" href="%s">صفحة القسم: %s ←</a>'
            '<div class="rel rv">%s</div>' % (hub['section_page'], hub['section_label'], rel)
            + hubbody + CTA + secnav + '</div></main>')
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
    # Every article file in the sitemap must be listed here, or Google never finds it.
    # Pages that live outside the hub data (older strays) get their own group rather than being orphaned.
    listed = set()
    for key, _ in SECTIONS:
        for x in section_articles(key):
            listed.add(x['href'])
    extra = []
    for f in sorted(glob.glob('articles/*.html')):
        name = os.path.basename(f)
        if name.startswith('hub-') or f in SKIP_SITEMAP:
            continue
        href = '/articles/' + name
        if href in listed:
            continue
        h = open(f, encoding='utf-8').read()
        m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
        title = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else name
        extra.append((href, title))
    if extra:
        lists.append('<h3 class="rv">مقالات أخرى</h3><ul>%s</ul>'
                     % ''.join('<li><a href="%s">%s</a></li>' % e for e in extra))
        print('articles.html: %d article file(s) in the sitemap are listed under «مقالات أخرى»' % len(extra))

    desc = ('%d مقالاً عربياً عملياً عن السيراميك والبورسلان والجرانيت والأدوات الصحية والخلاطات والدش والمسابح والعوازل، '
            'من معرض محمد رضا بركات في باب أنطاكية، حلب.' % total)
    url = BASE + '/articles.html'
    schema = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'مقالات ونصائح - معرض محمد رضا بركات',
               'inLanguage': 'ar', 'url': url, 'isPartOf': {'@id': BASE + '/#business'}}]
    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>مقالات السيراميك والأدوات الصحية في حلب</title>'
            f'<meta name="description" content="{desc}">'
            f'<link rel="canonical" href="{url}"><meta name="robots" content="index, follow, max-image-preview:large">'
            '<meta property="og:type" content="website"><meta property="og:locale" content="ar_AR">'
            '<meta property="og:site_name" content="معرض محمد رضا بركات">'
            '<meta property="og:title" content="مقالات ونصائح عن السيراميك والأدوات الصحية">'
            f'<meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">'
            + og_tags(OG_DEFAULT, 'مقالات ونصائح - معرض محمد رضا بركات') +
            '<meta name="twitter:card" content="summary_large_image">'
            '<meta name="twitter:title" content="مقالات ونصائح عن السيراميك والأدوات الصحية">'
            f'<meta name="twitter:description" content="{desc}">'
            '<link rel="stylesheet" href="/site.css">' + ''.join(ld(s) for s in schema) + '</head><body>')
    hero = ('<div class="hero"><div class="wrap in"><h1>مقالات ونصائح</h1>'
            '<p class="lead">معلومات عملية عن السيراميك والبورسلان والجرانيت والأدوات الصحية، مكتوبة لمن يجهّز بيته في حلب ويحتاج أن يفهم قبل أن يشتري.</p></div></div>')
    main = ('<main><div class="wrap"><p class="lead">اختر القسم الذي يهمك، فتجد فيه كل ما كتبناه عنه. كل مقال يقودك في النهاية إلى صفحة القسم في المعرض.</p>'
            '<h2 class="sec">مقالات حسب القسم</h2><div class="grid">%s</div>'
            '<h2 class="sec">المقالات داخل أقسامها</h2>%s</div></main>' % (''.join(cards), ''.join(lists)))
    open('articles.html', 'w', encoding='utf-8').write(head + NAV + hero + main + FOOT + '</body></html>')

SKIP_SITEMAP = {'404.html', 'articles/sual-khallat.html', 'articles/roba-fugha-akhta-warsha.html', 'articles/khallat-makhfi.html', 'articles/khallat-makhfi-ashkal.html', 'articles/khallat-makhfi-aw-zahir.html', 'articles/tarkib-khallat-makhfi.html'}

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
        if f.endswith('.html') and f not in SKIP_SITEMAP and ('articles/'+f) not in SKIP_SITEMAP and not f.startswith('google'):
            urls.append((f, '0.9' if f != 'index.html' else '1.0', 'weekly'))
    for f in sorted(os.listdir('articles')):
        if f.endswith('.html') and ('articles/' + f) not in SKIP_SITEMAP:
            urls.append(('articles/' + f, '0.8', 'monthly'))
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, p, c in urls:
        loc = BASE + '/' if u == 'index.html' else f'{BASE}/{u}'
        xml += f'<url><loc>{loc}</loc><lastmod>{_lastmod(u)}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n'
    xml += '</urlset>\n'
    open('sitemap.xml', 'w', encoding='utf-8').write(xml)
    return len(urls)

PHONE_TEXT = re.compile(r'(?:\+?963[\s-]?|00963[\s-]?)?0?9\d{2}[\s-]?\d{3}[\s-]?\d{3}')
PHONE_ISO_SPAN = '<span dir="ltr" style="unicode-bidi:isolate">%s</span>'


def isolate_phones(html):
    """Wrap every phone number that appears as text in an LTR isolate span.

    The rule is the owner's: the number must never reverse or break inside Arabic text.
    Doing it here, not by hand, means a hand-written page cannot reintroduce the defect.
    Attributes (href, tel:, wa.me) and script/style/title content are left alone.
    """
    tokens = re.split(r'(<[^>]*>)', html)
    out = []
    skip = 0          # inside script / style / title
    iso = 0           # inside an already isolated span
    for tok in tokens:
        if tok.startswith('<'):
            low = tok.lower()
            if re.match(r'<(script|style|title)\b', low):
                skip += 1
            elif re.match(r'</(script|style|title)>', low):
                skip = max(0, skip - 1)
            elif low.startswith('<span') and 'unicode-bidi:isolate' in tok:
                iso += 1
            elif low.startswith('</span'):
                iso = max(0, iso - 1)
            out.append(tok)
            continue
        if skip or iso or '<' in tok or '>' in tok:
            out.append(tok)
            continue
        out.append(PHONE_TEXT.sub(lambda m: PHONE_ISO_SPAN % m.group(0), tok))
    return ''.join(out)


def isolate_phones_all():
    import glob as _g
    n = 0
    for f in sorted(_g.glob('*.html')) + sorted(_g.glob('articles/*.html')):
        if f == '404.html' or f.startswith('google'):
            continue
        h = open(f, encoding='utf-8').read()
        if 'http-equiv="refresh"' in h:
            continue
        new = isolate_phones(h)
        if new != h:
            open(f, 'w', encoding='utf-8').write(new)
            n += 1
    return n

def apply_variants_all():
    """Drop the old spelling note and write the variants into the pages themselves.
    A family is touched only while the page carries one spelling of it, so a rebuild changes
    nothing, and a page that gains new text later still gets its other spelling."""
    n = 0
    for f in sorted(glob.glob('*.html')) + sorted(glob.glob('articles/*.html')):
        if f == '404.html' or f.startswith('google'):
            continue
        h = open(f, encoding='utf-8').read()
        if 'http-equiv="refresh"' in h:
            continue
        before = h
        _SALT[0] = zlib.crc32(f.encode('utf-8')) % 3
        h = h.replace(MARK, '')
        h = re.sub(r'<p class="aliases">.*?</p>\s*', '', h, flags=re.S)
        _PLAN.clear()
        sp0 = _main_span(h)
        body0 = _plain(h[sp0[0]:sp0[1]]) if sp0 else _plain(h)
        for primary, vs in VARIANTS.items():
            c = len(_word_re(primary).findall(body0))
            if not c or any(v in body0 for v in vs):
                continue
            if c == 1:
                _PLAN[primary] = 'bracket'
            elif c == 2:
                _PLAN[primary] = 'second'
            else:
                _PLAN[primary] = 'cycle'
        if _PLAN:
            h = _vary_faq(h)
            sp = _main_span(h)
            if sp:
                a, b = sp
                fs = _faq_span(h)
                if fs and a <= fs[0] < b:
                    fa, fb = fs
                    region = _vary_text(h[a:fa]) + h[fa:fb] + _vary_text(h[fb:b])
                else:
                    region = _vary_text(h[a:b])
                h = h[:a] + region + h[b:]
            else:
                h = _vary_text(h)
            h = _ensure_variant(h)
        if h != before:
            open(f, 'w', encoding='utf-8').write(h)
            n += 1
    return n

def cross_links_all():
    """Owner's rule, 26 Dec 2026: every new article must be reachable by internal links
    from pages that already exist and are indexed, not only from its section page.
    Blocks are rebuilt from _build/crosslinks.json on every build, so the step is idempotent."""
    import glob as _g, json as _j
    p = '_build/crosslinks.json'
    if not os.path.exists(p):
        return 0
    items = _j.load(open(p, encoding='utf-8'))
    for f in sorted(_g.glob('*.html')) + sorted(_g.glob('articles/*.html')):
        h = open(f, encoding='utf-8').read()
        if 'data-xref="auto"' not in h:
            continue
        h2 = re.sub(r'<div class="rel rv" data-xref="auto">.*?</div>', '', h, flags=re.S)
        h2 = re.sub(r'<p class="xref" data-xref="auto">.*?</p>', '', h2, flags=re.S)
        if h2 != h:
            open(f, 'w', encoding='utf-8').write(h2)
    n = 0
    # keep the newest few per page: two new articles a day would otherwise bury a page in link cards
    MAX_XREF = 6
    _seen = {}
    for it in items:
        for _src in it['sources']:
            _seen.setdefault(_src, []).append(it)
    _keep_ids = set()
    for _src, _its in _seen.items():
        for _x in _its[-MAX_XREF:]:
            _keep_ids.add(id(_x))
    for it in items:
        if id(it) not in _keep_ids and not it.get('line'):
            continue
        if it.get('line'):
            block = '<p class="xref" data-xref="auto">%s</p>' % it['line']
            for src in it['sources']:
                if not os.path.exists(src):
                    print('crosslink: missing source', src)
                    continue
                h = open(src, encoding='utf-8').read()
                if block in h:
                    continue
                if '</main>' in h:
                    h = h.replace('</main>', block + '</main>', 1)
                else:
                    continue
                open(src, 'w', encoding='utf-8').write(h)
                n += 1
            continue
        block = ('<div class="rel rv" data-xref="auto"><a href="%s">%s<span class="k">%s</span></a></div>'
                 % (it['target'], it['title'], it['sub']))
        for src in it['sources']:
            if not os.path.exists(src):
                print('crosslink: missing source', src)
                continue
            h = open(src, encoding='utf-8').read()
            if it['target'] in h:
                continue
            if '</main>' in h:
                h = h.replace('</main>', block + '</main>', 1)
            elif '<footer' in h:
                i = h.find('<footer'); h = h[:i] + block + h[i:]
            else:
                continue
            open(src, 'w', encoding='utf-8').write(h)
            n += 1
    return n

def noindex_test_pages():
    """Preview pages under test/ stay reachable by link but must never be indexed.
    The owner keeps the 3D preview live; this makes sure a rebuild cannot drop its noindex."""
    import glob as _g
    n = 0
    for f in sorted(_g.glob('test/*.html')):
        h = open(f, encoding='utf-8').read()
        if 'name="robots"' in h and 'noindex' in h:
            continue
        tag = '<meta name="robots" content="noindex, nofollow">'
        if '</head>' in h:
            h = h.replace('</head>', tag + '</head>', 1)
        elif '<body' in h:
            h = h.replace('<body', tag + '<body', 1)
        else:
            continue
        open(f, 'w', encoding='utf-8').write(h)
        n += 1
    return n

def validate():
    """Fail loudly if any article points at an image that is not a real file."""
    import os as _os, re as _re
    errs = []
    for a in NEW:
        slug = a['slug']
        h = a['hero'][0]
        hp = h if h.startswith('/') else '/' + h
        if not _os.path.exists(hp[1:]):
            errs.append((slug, 'hero-missing', hp))
        wp = hp.rsplit('.', 1)[0] + '.webp'
        if not _os.path.exists(wp[1:]):
            errs.append((slug, 'hero-webp-missing', wp))
        bf = '_build/bodies/%s.html' % slug
        if not _os.path.exists(bf):
            errs.append((slug, 'body-missing', bf))
        else:
            body = open(bf, encoding='utf-8').read()
            for m in _re.findall(r'src="/?([^"]+\.(?:jpg|jpeg|webp|png))"', body):
                if not _os.path.exists(m):
                    errs.append((slug, 'body-image-missing', '/' + m))
        if not _os.path.exists('_build/faqs/%s.json' % slug):
            errs.append((slug, 'faq-missing', slug))
    if errs:
        print('VALIDATION FAILED — %d problem(s):' % len(errs))
        for e in errs[:60]:
            print('   ', e[0], e[1], e[2])
        raise SystemExit(1)
    print('validation ok:', len(NEW), 'articles, all hero and body images resolve')

if __name__ == '__main__':
    validate()
    for a in NEW:
        render_article(a)
    for key, _ in SECTIONS:
        render_hub(key)
    render_articles_page()
    n = render_sitemaps()
    print('cross links added on:', cross_links_all(), 'pages')
    print('noindex added on:', noindex_test_pages(), 'test page(s)')
    print('variant spellings written in on:', apply_variants_all(), 'pages')
    print('phone numbers isolated on:', isolate_phones_all(), 'pages')
    print('articles:', len(NEW), 'hubs:', len(SECTIONS), 'sitemap urls:', n)
