# -*- coding: utf-8 -*-
"""Spec V2 — phases A, B, C and E. Idempotent, phase-scoped patcher.

    python3 _build/v2_abc_e.py A B C E      # everything
    python3 _build/v2_abc_e.py A            # one phase, for a per-phase commit

Never touches: prices, stock, ratings, SKUs, page names or URLs, the sitemap's
structure, the calculator (phase D) or performance work (phase F).
"""
import io, os, re, json, glob, urllib.parse, sys

BASE = 'https://redabarakat-showroom.github.io'
PHONE_INT = '963951473569'
TODAY = '2026-12-25'
WA = 'https://wa.me/%s' % PHONE_INT

# Section name used in the WhatsApp prefill — no stock or availability claim.
SECTIONS = {
    'siramik-wa-ghranit.html': 'السيراميك والبلاط',
    'ghranit.html': 'الجرانيت والمجالي',
    'adawat-sihhiya.html': 'أدوات صحية',
    'khallatat-wa-saybat-dush.html': 'الخلاطات وسيبات الدش',
    'khallatat-makhfiya.html': 'الخلاطات المخفية',
    'bikadush.html': 'البيكادوش',
    'ahwad-almatabikh.html': 'أحواض المطابخ',
    'khazan-wa-maghasil-alhammam.html': 'خزن ومغاسل الحمام',
    'maghasil-alteb.html': 'مغاسل الطب',
    'maraya.html': 'المرايا',
    'iksaswarat.html': 'الإكسسوارات',
    'afran-wa-butughaz-wa-filtar.html': 'الأفران والبوتوغاز',
    'lawasiq-wa-robat.html': 'لواصق وروبات',
    'awazil.html': 'العوازل',
    'marakat-siramik-wa-adawat-sihhiya-halab.html': 'الماركات التي نتعامل بها',
    'mahallat-siramik-halab.html': 'محلات السيراميك في حلب',
    'mahallat-jaranit-halab.html': 'محلات الجرانيت في حلب',
    'maared-bursalan-halab.html': 'معارض البورسلان في حلب',
    'maared-khallatat.html': 'معارض الخلاطات',
    'maghasil-wa-hammamat.html': 'المغاسل والحمامات',
    'hanafiyat.html': 'الحنفيات',
    'iksaswarat-hammamat.html': 'إكسسوارات الحمامات',
    'aleppo-ceramic-sanitary-ware.html': 'دليل المنتجات',
    'maarad-muhammad-rida-barakat.html': 'المعرض وبيانات التواصل',
}

# Only real product sections get the section-named enquiry; guide pages do not.
SECTION_PAGES = {k: SECTIONS[k] for k in (
    'siramik-wa-ghranit.html', 'ghranit.html', 'adawat-sihhiya.html',
    'khallatat-wa-saybat-dush.html', 'khallatat-makhfiya.html', 'bikadush.html',
    'ahwad-almatabikh.html', 'khazan-wa-maghasil-alhammam.html', 'maghasil-alteb.html',
    'maraya.html', 'iksaswarat.html', 'afran-wa-butughaz-wa-filtar.html',
    'lawasiq-wa-robat.html', 'awazil.html', 'marakat-siramik-wa-adawat-sihhiya-halab.html')}

changed = []


def rd(p):
    with io.open(p, encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with io.open(p, 'w', encoding='utf-8') as f:
        f.write(s)


def note(p):
    if p not in changed:
        changed.append(p)


def wa(text):
    return '%s?text=%s' % (WA, urllib.parse.quote(text, safe=''))


def section_msg(name):
    return 'مرحباً، أرغب بالاستفسار عن قسم «%s» في معرض محمد رضا بركات. سؤالي: ' % name


def inq(msg, name):
    """One enquiry button per section. The message names the section and asks a
    question; it never claims the item is in stock."""
    return ('<a class="inq" href="%s" aria-label="استفسار على واتساب عن قسم %s" '
            'data-a="استفسار على واتساب عن قسم %s" data-e="Enquire on WhatsApp about %s">'
            '<span data-l="ar" lang="ar">استفسار واتساب</span>'
            '<span data-l="en" lang="en">Enquire on WhatsApp</span></a>'
            % (wa(msg), name, name, name))


# ------------------------------------------------------------------ phase A
def phase_a():
    p = 'index.html'
    h = rd(p); orig = h

    # charset belongs first in <head>
    if h.count('<meta charset="utf-8">') == 1 and '<head>\n<meta charset="utf-8">' not in h:
        h = h.replace('<head>\n<meta name="google-site-verification"',
                      '<head>\n<meta charset="utf-8">\n<meta name="google-site-verification"', 1)
        h = h.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta charset="utf-8">',
                      '<meta name="viewport" content="width=device-width, initial-scale=1">', 1)

    # every language segment carries its own lang
    h = h.replace('data-l="ar">', 'data-l="ar" lang="ar">').replace('data-l="en">', 'data-l="en" lang="en">')

    # the language button says where it takes you
    h = h.replace('<button class="lang" id="lang">English</button>',
                  '<button class="lang" id="lang" type="button" lang="en" aria-label="Switch to English">English</button>', 1)
    old_tog = ("b.onclick=function(){var en=h.lang!=='en';h.lang=en?'en':'ar';h.dir=en?'ltr':'rtl';"
               "b.textContent=en?'العربية':'English'};")
    new_tog = ("b.onclick=function(){var en=h.lang!=='en';h.lang=en?'en':'ar';h.dir=en?'ltr':'rtl';"
               "b.textContent=en?'العربية':'English';b.lang=en?'ar':'en';"
               "b.setAttribute('aria-label',en?'التبديل إلى العربية':'Switch to English');"
               "var q=document.querySelectorAll('.inq');for(var i=0;i<q.length;i++){"
               "q[i].setAttribute('aria-label',en?q[i].dataset.e:q[i].dataset.a)}};")
    if old_tog in h:
        h = h.replace(old_tog, new_tog, 1)

    # the one business entity: real logo, departments that are real section pages
    m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', h, re.S)
    if m:
        ld = json.loads(m.group(2))
        ld.pop('hasOfferCatalog', None)
        ld.pop('inLanguage', None)  # not a LocalBusiness property; the page declares lang
        ld['logo'] = BASE + '/logo-emblem-transparent.png'
        # department's range is Organization; there is no schema.org Department type
        ld['department'] = [
            {'@type': 'Organization', 'name': 'سيراميك وبورسلان وجرانيت', 'url': BASE + '/siramik-wa-ghranit.html'},
            {'@type': 'Organization', 'name': 'مواد لاصقة وعازلة', 'url': BASE + '/lawasiq-wa-robat.html'},
            {'@type': 'Organization', 'name': 'كراسي التواليت', 'url': BASE + '/adawat-sihhiya.html'},
            {'@type': 'Organization', 'name': 'المغاسل وخزن الحمام', 'url': BASE + '/khazan-wa-maghasil-alhammam.html'},
            {'@type': 'Organization', 'name': 'الدوش والجاكوزي', 'url': BASE + '/bikadush.html'},
            {'@type': 'Organization', 'name': 'خلاطات المياه', 'url': BASE + '/khallatat-wa-saybat-dush.html'},
            {'@type': 'Organization', 'name': 'أحواض المطبخ', 'url': BASE + '/ahwad-almatabikh.html'},
        ]
        h = h.replace(m.group(2), json.dumps(ld, ensure_ascii=False, separators=(', ', ': ')), 1)
    if h != orig:
        wr(p, h); note(p)

    # the "about the showroom" page described the same @id with a different type and url
    p2 = 'maarad-muhammad-rida-barakat.html'
    if os.path.exists(p2):
        h = rd(p2); orig = h
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
        if m:
            ld = json.loads(m.group(2))
            if ld.get('@id') == BASE + '/#business':
                ld['@type'] = ['HomeGoodsStore', 'LocalBusiness']
                ld['url'] = BASE + '/'
                h = h.replace(m.group(2), json.dumps(ld, ensure_ascii=False, separators=(', ', ': ')), 1)
        if h != orig:
            wr(p2, h); note(p2)


# ------------------------------------------------------------------ phase B
def phase_b():
    p = 'index.html'
    h = rd(p); orig = h

    # the final number is in the HTML: 14 / 5 / 6, and 6/7 keeps its /7
    for n in (14, 5, 6):
        h = h.replace('<i class="cnt" data-to="%d">0</i>' % n, '<i class="cnt" data-to="%d">%d</i>' % (n, n))

    # the animation counts up to that number and never resets it to zero
    old_co = ('var co=new IntersectionObserver(function(e){e.forEach(function(x){if(!x.isIntersecting)return;'
              'co.unobserve(x.target);var el=x.target,to=+el.dataset.to,t0=null;function f(t){if(t0===null)t0=t;'
              'var p=Math.min((t-t0)/1400,1);el.textContent=Math.round(to*(1-Math.pow(1-p,3)));if(p<1)'
              'requestAnimationFrame(f)}reduce?el.textContent=to:requestAnimationFrame(f)})},{threshold:.5});')
    new_co = ('var co=new IntersectionObserver(function(e){e.forEach(function(x){if(!x.isIntersecting)return;'
              'co.unobserve(x.target);var el=x.target,to=+el.dataset.to;if(!(to>0))return;'
              'if(reduce){el.textContent=to;return}'
              'var from=Math.max(1,to-4),t0=null;function f(t){if(t0===null)t0=t;var p=Math.min((t-t0)/1200,1);'
              'el.textContent=Math.round(from+(to-from)*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f);'
              'else el.textContent=to}requestAnimationFrame(f)})},{threshold:.5});')
    if old_co in h:
        h = h.replace(old_co, new_co, 1)

    # brands: the duplicated run is for the eye only
    m = re.search(r'<div class="marq rv"><div class="track">(.*?)</div></div>', h, re.S)
    if m and 'aria-hidden="true">' not in m.group(1):
        inner = m.group(1)
        spans = re.findall(r'<span>(.*?)</span>', inner)
        if len(spans) == 10:
            h = h.replace(inner, ''.join('<span>%s</span>' % s for s in spans[:5]) +
                          ''.join('<span aria-hidden="true">%s</span>' % s for s in spans[5:]), 1)
    if '<span lang="en" dir="ltr">' not in h:
        for lat in ('Grohe', 'Apollo', 'Samteco', 'Gromix', 'Sophia'):
            h = re.sub(r'<span( aria-hidden="true")?>(%s) \|' % lat,
                       lambda mm: '<span%s><span lang="en" dir="ltr">%s</span> |' % (mm.group(1) or '', lat), h)
    if h != orig:
        wr(p, h); note(p)


# ------------------------------------------------------------------ phase C
def phase_c():
    p = 'index.html'
    h = rd(p); orig = h

    # the two above-the-fold logos are not lazy; the hero one is the LCP
    h = h.replace('<img src="logo-emblem-white.png" alt="شعار معرض محمد رضا بركات" width="360" height="360" loading="lazy" decoding="async">',
                  '<img src="logo-emblem-white.png" alt="شعار معرض محمد رضا بركات" width="360" height="360" loading="eager" decoding="async">')
    h = h.replace('width="360" height="360" loading="eager" decoding="async"></picture><div class="ln">',
                  'width="360" height="360" loading="eager" fetchpriority="high" decoding="async"></picture><div class="ln">')

    # control names in Arabic; the lightbox repeats the alt of the image it shows
    h = h.replace('<button id="lbx" aria-label="close">', '<button id="lbx" aria-label="إغلاق">')
    h = h.replace('<button id="lbp" aria-label="prev">', '<button id="lbp" aria-label="الصورة السابقة">')
    h = h.replace('<button id="lbn" aria-label="next">', '<button id="lbn" aria-label="الصورة التالية">')
    h = h.replace('<button id="top-btn" aria-label="top">', '<button id="top-btn" aria-label="العودة إلى أعلى الصفحة">')
    h = h.replace('aria-label="WhatsApp">WA<', 'aria-label="واتساب">WA<')
    h = h.replace('aria-label="Call">Tel<', 'aria-label="اتصال هاتفي">Tel<')
    h = h.replace("li.src=im.src;lb.classList.add('on')", "li.src=im.src;li.alt=im.alt||'';lb.classList.add('on')")

    # contrast: gold numerals on white were 2.4:1, white on the CTA green 3.32:1
    h = h.replace('style="color:var(--gold);font-weight:bold"', 'style="color:#8a6a1f;font-weight:bold"')
    h = h.replace('.btn.wa{background:#25a15a;color:#fff}', '.btn.wa{background:#1e7d46;color:#fff}')
    h = h.replace('.fab .w2{background:#25a15a;', '.fab .w2{background:#1e7d46;')
    h = h.replace('#25a15a99', '#1e7d4699').replace('#25a15a00', '#1e7d4600')

    # a dead empty list item in the main nav
    h = h.replace('<li></li>\n', '')

    css_add = ('a:focus-visible,button:focus-visible,[tabindex]:focus-visible{outline:3px solid #c9a24a;'
               'outline-offset:3px;box-shadow:0 0 0 6px rgba(20,48,74,.55);border-radius:6px}'
               '.cnt{font-style:normal}\n')
    if 'a:focus-visible' not in h:
        h = h.replace('</style>', css_add + '</style>', 1)
    if h != orig:
        wr(p, h); note(p)

    # hero images are explicitly eager everywhere
    for f in sorted(glob.glob('*.html') + glob.glob('articles/*.html')):
        h = rd(f); orig = h
        h = re.sub(r'<img\b[^>]*fetchpriority="high"[^>]*>',
                   lambda mm: mm.group(0) if 'loading=' in mm.group(0)
                   else mm.group(0).replace('<img ', '<img loading="eager" ', 1), h)
        if h != orig:
            wr(f, h); note(f)

    # validity: figcaption belongs to <figure>, and a bare & in a URL is not HTML
    for f in sorted(glob.glob('*.html') + glob.glob('articles/*.html')):
        h = rd(f); orig = h
        h = re.sub(r'(<img\b[^>]*>)(<figcaption>.*?</figcaption>)</picture>', r'\1</picture>\2', h, flags=re.S)
        h = re.sub(r'(<img\b[^>]*>)(<figcaption>.*?</figcaption>)(</figure>)', r'\1</picture>\2\3', h, flags=re.S)
        h = h.replace('&z=15&hl=ar&output=embed', '&amp;z=15&amp;hl=ar&amp;output=embed')
        # a related-article link pointed at a page that was never published
        h = h.replace('<a href="/articles/waterproofing-membrane-corner-tape-band.html">شريط الزوايا<span class="k">التقوية</span></a>',
                      '<a href="/articles/azl-alsath-wa-awazil-almabani.html">عزل الأسطح وعوازل المباني<span class="k">العوازل</span></a>')
        if h != orig:
            wr(f, h); note(f)

    # one focus ring for the pages that share site.css
    c = 'site.css'
    s = rd(c)
    if 'a:focus-visible' not in s:
        s += ('\n/* visible focus for keyboard users on light and dark surfaces */\n'
              'a:focus-visible,button:focus-visible,[tabindex]:focus-visible{outline:3px solid #c9a24a;'
              'outline-offset:3px;box-shadow:0 0 0 6px rgba(14,36,56,.55);border-radius:6px}\n')
        wr(c, s); note(c)


# ------------------------------------------------------------------ phase E
def phase_e():
    p = 'index.html'
    h = rd(p); orig = h

    if 'class="inq"' not in h:
        parts = h.split('<div class="cat rv tilt">')
        out = [parts[0]]
        for seg in parts[1:]:
            nm = re.search(r'<h3>.*?<span data-l="ar" lang="ar">(.*?)</span>', seg, re.S)
            if nm and '</ul>' in seg:
                name = nm.group(1).strip()
                idx = seg.rfind('</ul>') + 5
                seg = seg[:idx] + inq(section_msg(name), name) + seg[idx:]
            out.append(seg)
        h = '<div class="cat rv tilt">'.join(out)

        def aq(mm):
            href, name, desc = mm.group(1), mm.group(2), mm.group(3)
            plain = re.sub(r'<[^>]+>', '', name).strip()
            return ('<div class="aqw"><a class="aq" href="%s"><b>%s</b><span>%s</span></a>%s</div>'
                    % (href, name, desc, inq(section_msg(plain), plain)))
        h = re.sub(r'<a class="aq" href="([^"]+)"><b>(.*?)</b><span>(.*?)</span></a>', aq, h)

    css_add = ('.inq{display:inline-block;margin-top:10px;padding:6px 12px;border:1px solid #c9a24a;'
               'border-radius:999px;font-size:13px;font-weight:700;color:#14304a;text-decoration:none;'
               'line-height:1.6}.inq:hover{background:#f6efdd}'
               '.aqw{display:flex;flex-direction:column;align-items:flex-start}.aqw .aq{flex:1;width:100%}\n')
    if '.inq{display:inline-block' not in h:
        h = h.replace('</style>', css_add + '</style>', 1)
    if h != orig:
        wr(p, h); note(p)

    # a section-named WhatsApp prefill on each product-section page's CTA
    # (guide, comparison and "about the showroom" pages keep the plain link)
    for f, name in SECTION_PAGES.items():
        if not os.path.exists(f):
            continue
        h = rd(f); orig = h
        m = re.search(r'<div class="cta">.*?</div>', h, re.S)
        if m:
            new = m.group(0).replace('href="%s"' % WA, 'href="%s"' % wa(section_msg(name)), 1)
            if new != m.group(0):
                h = h.replace(m.group(0), new, 1)
        if h != orig:
            wr(f, h); note(f)

    # the engineers page: how to ask for a quantity quote, and what to send
    p = 'tawrid-balat-lilmuhandisin-walmuqawilin.html'
    if os.path.exists(p):
        h = rd(p)
        if 'طلب عرض سعر للكميات</h2>' not in h:
            anchor = '<h2 class="rv">أسئلة تُسأل عندنا</h2>'
            assert anchor in h, 'FAQ heading not found'
            h = h.replace(anchor, QUOTE_BLOCK + anchor, 1)
            wr(p, h); note(p)


QUOTE_BLOCK = (
 '<h2 class="rv">طلب عرض سعر للكميات</h2>'
 '<p>عرض السعر للكميات يُبنى على قائمة مكتوبة، لا على مكالمة قصيرة: القائمة الكاملة تسمح بقراءة المقاس '
 'والتصنيف والكمية معاً. أرسلها على واتساب أو اطبعها وأحضرها للمعرض.</p>'
 '<h3>ما يُكتب في القائمة</h3>'
 '<ul>'
 '<li>اسم المشروع أو اسمك، ومكان التسليم (الحي أو المدينة)، والتاريخ الذي تحتاج فيه التسليم.</li>'
 '<li>البنود بنداً بنداً: بلاط أم لاصق أم روبة أم فاصل، مع النوع والمقاس.</li>'
 '<li>الكمية لكل بند بالمتر المربع، أو بعدد العلب والأكياس إن كانت محددة سلفاً.</li>'
 '<li>المساحة الإجمالية ونسبة الهدر المعتمدة (10٪ أو 15٪ أو أكثر للألواح الكبيرة).</li>'
 '<li>تصنيف اللاصق إن كان مكتوباً في المواصفات (C2TE أو S1)، وعرض الفاصل المطلوب.</li>'
 '<li>هل الكمية دفعة واحدة أم على مراحل، واسم من يستلم على الموقع ورقمه.</li>'
 '<li>صورة المخطط أو جدول الكميات إن وُجد.</li>'
 '</ul>'
 '<p>السعر يتبع المقاس والتصنيف والكمية، وموعد التسليم يتبع الدفعة المتوفرة، لذلك تُقرأ القائمة كاملة قبل الرد. '
 'وإن كانت الكمية موزّعة على مراحل، اذكرها من البداية حتى تكون المراحل من دفعة واحدة.</p>'
 '<p><a class="btn-wa" style="display:inline-block;padding:12px 20px;border-radius:999px;background:#c9a24a;'
 'color:#231a06;font-weight:700;text-decoration:none" href="%s">أرسل قائمة الكميات على واتساب</a> '
 'أو اتصل: <a href="tel:+963951473569" dir="ltr"><span dir="ltr" style="unicode-bidi:isolate">+963 951 473 569</span></a></p>'
 '<p>ساعات الرد خلال دوام المعرض: السبت إلى الخميس 9:00 صباحاً حتى 9:00 مساءً، والجمعة مغلق.</p>') % wa(
    'مرحباً، أرغب بعرض سعر للكميات. المشروع: — مكان التسليم: — تاريخ التسليم: — '
    'البنود (النوع والمقاس والكمية): — الهدر المعتمد: — اسم المستلم على الموقع ورقمه: ')


# --------------------------------------------------------------- sitemap
def patch_sitemap():
    p = 'sitemap.xml'
    h = rd(p); orig = h
    for f in changed:
        if not f.endswith('.html'):
            continue
        url = BASE + '/' + ('' if f == 'index.html' else f)
        h = re.sub(r'(<loc>%s</loc><lastmod>)[0-9-]+(</lastmod>)' % re.escape(url),
                   r'\g<1>%s\2' % TODAY, h)
    if h != orig:
        wr(p, h); note(p)


PHASES = {'A': phase_a, 'B': phase_b, 'C': phase_c, 'E': phase_e}

if __name__ == '__main__':
    want = [a.upper() for a in sys.argv[1:]] or ['A', 'B', 'C', 'E']
    for w in want:
        if w not in PHASES:
            raise SystemExit('unknown phase %r (A, B, C, E)' % w)
        PHASES[w]()
    patch_sitemap()
    print('%s: %d files changed' % ('+'.join(want), len(changed)))
    for f in changed:
        print(' ', f)
