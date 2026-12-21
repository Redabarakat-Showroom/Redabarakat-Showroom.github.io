import json, re, os

# ---------- 1) hub heroes in data.json ----------
HUB_HERO = {
    'hub-afran-wa-butughaz-wa-filtar': dict(
        jpg='/kitchen-hood-distance-from-hob-guide.jpg',
        alt='شفاط مطبخ فوق بوتوغاز مع قياس المسافة بينهما'),
    'hub-iksaswarat': dict(
        jpg='/stainless-steel-304-bathroom-accessories.jpg',
        alt='إكسسوارات حمام ستانلس ستيل 304: حمّالة ورف وصحن صابون'),
    'hub-maraya': dict(
        jpg='/led-bathroom-mirror-anti-fog.jpg',
        alt='مرآة حمام بإضاءة LED وطبقة مانعة للغبش'),
    'hub-lawasiq-wa-robat': dict(
        jpg='/tile-grout-joint-width-2-3mm.jpg',
        alt='فاصل 2 إلى 3 مم بين بلاطتين مع روبة بعد التنظيف'),
}
d = json.load(open('_build/data.json', encoding='utf-8'))
changed = []
for k, v in HUB_HERO.items():
    h = d['hubs'].get(k)
    if h is None:
        print('MISSING HUB', k)
        continue
    if not h.get('hero_jpg'):
        h['hero_jpg'] = v['jpg']
        h['hero_webp'] = v['jpg'].rsplit('.', 1)[0] + '.webp'
        h['hero_alt'] = v['alt']
        changed.append(k)
json.dump(d, open('_build/data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('hub heroes set:', changed)

# ---------- 2) section pages with no image ----------
SECTION_FIG = {
    'afran-wa-butughaz-wa-filtar.html': ('/kitchen-hood-distance-from-hob-guide.jpg', 1200, 800,
        'المسافة بين الشفاط والبوتوغاز تحدد قوة السحب وسلامة التركيب',
        'صورة توضيحية — المسافة بين الشفاط والبوتوغاز تحدد قوة السحب وسلامة التركيب'),
    'iksaswarat.html': ('/stainless-steel-304-bathroom-accessories.jpg', 1200, 800,
        'إكسسوارات حمام ستانلس ستيل 304 على جدار مبلّط',
        'صورة توضيحية — إكسسوارات ستانلس 304: الحمّالة والرف وصحن الصابون'),
    'maraya.html': ('/led-bathroom-mirror-anti-fog.jpg', 1200, 800,
        'مرآة حمام بإضاءة LED مانعة للغبش فوق مغسلة',
        'صورة توضيحية — مرآة LED مانعة للغبش بإضاءة لمس'),
    'aleppo-ceramic-sanitary-ware.html': ('/showroom-aisle.jpg', 900, 1200,
        'ممر داخل معرض محمد رضا بركات: خلاطات ومغاسل وأدوات صحية',
        'من داخل المعرض — صف الخلاطات والمغاسل في باب أنطاكية، حلب'),
}
for page, (src, w, h, alt, cap) in SECTION_FIG.items():
    s = open(page, encoding='utf-8').read()
    if src in s:
        print('already has image:', page)
        continue
    fig = ('<figure class="hero-fig"><picture><source srcset="%s" type="image/webp">'
           '<img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></picture>'
           '<figcaption>%s</figcaption></figure>') % (src.rsplit('.', 1)[0] + '.webp', src, alt, w, h, cap)
    anchor = '<main><div class="wrap">'
    assert anchor in s, page
    s = s.replace(anchor, anchor + fig, 1)
    open(page, 'w', encoding='utf-8').write(s)
    print('figure added:', page)

# ---------- 3) captions for figures missing them ----------
CAPS = {
    '/bath-floor.jpg': 'صورة توضيحية — أرضية الحمام: بلاط مطفي مقاوم للانزلاق لا لامع',
    '/bath-wall-vs-floor.jpg': 'صورة توضيحية — الجدار لامع والأرضية مطفية: لكل واحد دوره',
    '/bath-tile-sizes.jpg': 'صورة توضيحية — تدرّج المقاسات من 30×30 إلى 60×120 سم على أرض المعرض',
    '/bath-light.jpg': 'صورة توضيحية — اللون يتغيّر مع الإضاءة: قارن العينة تحت ضوء أبيض ودافئ',
    '/bath-joints.jpg': 'صورة توضيحية — عرض الفاصل 2–3 مم ومحاذاته هي ما يحدد النتيجة النهائية',
    '/mixer-wall-finishes.jpg': 'صورة توضيحية — خمس تشطيبات لخلاط جدارى: كروم وستانلس وأسود مطفي وذهبي ونحاسي',
    '/mixer-wall-insitu.jpg': 'صورة توضيحية — خلاط جدارى مركّب: المخرج ثابت والتحكم بالمقبض',
    '/mixer-concealed-finishes.jpg': 'صورة توضيحية — تشطيبات الخلاط المخفي: الوجه وحده ظاهر',
    '/mixer-concealed-insitu.jpg': 'صورة توضيحية — خلاط مخفي مركّب على جدار مبلّط',
    '/tile-walls.jpg': 'صورة توضيحية — جدار مبلّط كامل: اللون والمقاس يُحسمان من الصورة النهائية',
    '/khurba-measure.jpg': 'صورة توضيحية — القياس على الأرض: الطول والارتفاع ومكان التصريف',
    '/khurba-check.jpg': 'صورة توضيحية — فحص البضاعة ورقم الدفعة قبل الشحن',
    '/khurba-first.jpg': 'صورة توضيحية — ما يُشترى أولاً: الأدوات الصحية قبل البلاط',
}
pages = ['articles/kayfa-takhtar-siramik-alhammam.html', 'articles/khallat-jidar-ashkal-wa-tashtibat.html',
         'articles/khallat-makhfi-ashkal.html', 'articles/sual-tajhiz-min-alkhurba.html']
added = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    for src, cap in CAPS.items():
        # find figure blocks containing this src and lacking figcaption
        for m in re.finditer(r'<figure\b(?:(?!</figure>).)*?</figure>', s, re.S):
            blk = m.group(0)
            if src in blk and '<figcaption' not in blk:
                new = blk.replace('</figure>', '<figcaption>%s</figcaption></figure>' % cap, 1)
                s = s.replace(blk, new, 1)
                added += 1
    open(p, 'w', encoding='utf-8').write(s)
print('captions added:', added)

# ---------- 4) the one svg diagram without caption ----------
p = 'articles/sual-tajhiz-min-alkhurba.html'
s = open(p, encoding='utf-8').read()
m = re.search(r'<figure\b(?:(?!</figure>).)*?<svg(?:(?!</figure>).)*?</figure>', s, re.S)
if m and '<figcaption' not in m.group(0):
    blk = m.group(0)
    new = blk.replace('</figure>', '<figcaption>ترتيب زمني: ما يُحسم قبل السفر وما لا يُحسم إلا على الأرض</figcaption></figure>', 1)
    s = s.replace(blk, new, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('svg caption added')
