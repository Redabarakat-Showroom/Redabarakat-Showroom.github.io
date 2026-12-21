# -*- coding: utf-8 -*-
import io, json, re

BASE='https://redabarakat-showroom.github.io'
NAME='معرض محمد رضا بركات'
PHONE='0951 473 569'
HOURS='السبت إلى الخميس، 9:00 صباحاً حتى 9:00 مساءً'

HEAD = '''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{base}/{slug}.html"><meta name="robots" content="index, follow">
<meta property="og:type" content="article"><meta property="og:locale" content="ar_SY"><meta property="og:site_name" content="{name}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{base}/{slug}.html"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{breadcrumb}</script>
<script type="application/ld+json">{page_ld}</script>
<script type="application/ld+json">{faq_ld}</script>
</head><body>
<header class="hdr" id="hdr"><div class="wrap bar"><a class="brand" href="/"><span class="dot"></span> {name}</a><nav><a href="/">الرئيسية</a><a href="/#aqsam">الأقسام</a><a href="/articles.html">مقالات ونصائح</a><a href="/aleppo-ceramic-sanitary-ware.html">دليل المنتجات</a></nav></div></header>
<div class="hero"><div class="wrap in"><div class="crumb"><a href="/">الرئيسية</a> › <a href="/#aqsam">الأقسام</a> › {crumb}</div><h1>{h1}</h1><p class="lead">{lead}</p></div></div>
<main><div class="wrap">
'''

TAIL = '''<div class="cta">زورونا في المعرض — باب أنطاكية، حلب — {hours} — أو راسلونا على واتساب <a href="https://wa.me/963951473569"><span dir="ltr" style="unicode-bidi:isolate">{phone}</span></a></div>
{related}
<div class="secnav"><h2 class="rv">أقسام أخرى في المعرض</h2>{secnav}</div>
</div></main>
<footer><div class="wrap">{name} — سيراميك وبورسلان وجرانيت وأدوات صحية — باب أنطاكية، حلب<br>هاتف وواتساب <a href="https://wa.me/963951473569"><span dir="ltr" style="unicode-bidi:isolate">{phone}</span></a> · <a href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">موقعنا على خرائط جوجل</a> · <a href="/articles.html">المقالات</a></div></footer>
<div class="mbar" id="mbar"><a class="wa" href="https://wa.me/963951473569">واتساب</a><a class="mp" href="https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA">الموقع</a></div><script src="/site.js" defer></script></body></html>
'''

def fig(img, alt, cap, w=1200, h=800):
    return ('<figure class="hero-fig rv"><picture><source srcset="/%s.webp" type="image/webp">'
            '<img src="/%s.jpg" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">'
            '<figcaption>%s</figcaption></picture></figure>') % (img, img, alt, w, h, cap)

BIZ = {"@type": "Store", "name": NAME, "telephone": "+963951473569",
       "address": {"@type": "PostalAddress", "streetAddress": "باب أنطاكية", "addressLocality": "حلب", "addressCountry": "SY"},
       "openingHours": "Sa-Th 09:00-21:00",
       "hasMap": "https://maps.app.goo.gl/6Z2VJ7e5rSLnW3YTA"}

def render(p):
    slug = p['slug']
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "الأقسام", "item": BASE + "/#aqsam"},
        {"@type": "ListItem", "position": 3, "name": p['crumb'], "item": "%s/%s.html" % (BASE, slug)}]}
    page_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": p['h1'], "description": p['desc'],
               "inLanguage": "ar", "url": "%s/%s.html" % (BASE, slug),
               "isPartOf": {"@id": BASE + "/#business"}, "about": BIZ}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}
    related = '<h2 class="rv">مقالات تفيدك قبل الشراء</h2><div class="rel rv">' + ''.join(
        '<a href="/articles/%s.html">%s<span class="k">%s</span></a>' % (s, t, k) for s, t, k in p['related']) + '</div>'
    secnav = ''.join('<a href="/%s">%s</a>' % (s, t) for s, t in p['secnav'])
    body = p['body'] + '<h2 class="rv">أسئلة تُسأل عندنا</h2>' + ''.join(
        '<h3>%s</h3><p>%s</p>' % (q, a) for q, a in p['faq'])
    html = HEAD.format(title=p['title'], desc=p['desc'], base=BASE, slug=slug, name=NAME,
                       breadcrumb=json.dumps(bc, ensure_ascii=False), page_ld=json.dumps(page_ld, ensure_ascii=False),
                       faq_ld=json.dumps(faq_ld, ensure_ascii=False), crumb=p['crumb'], h1=p['h1'], lead=p['lead'])
    html += '<a class="hubb" href="/%s">صفحة القسم: %s ←</a>' % (p['section'], p['section_label'])
    html += body
    html += TAIL.format(hours=HOURS, phone=PHONE, phone_raw='0951473569', related=related, secnav=secnav, name=NAME)
    io.open(slug + '.html', 'w', encoding='utf-8').write(html)
    return slug

if __name__ == '__main__':
    import landing_data
    for p in landing_data.PAGES:
        print('wrote', render(p))
