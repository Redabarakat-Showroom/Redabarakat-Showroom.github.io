# -*- coding: utf-8 -*-
"""Split /masabih.html into a section hub + one page per section + a Q&A index.
Owner's request, 31 Dec 2026: one page per topic so a visitor lands where they asked,
without losing any of the content already written."""
import io, json, re

BASE = 'https://redabarakat-showroom.github.io'
s = io.open('/tmp/orig-masabih.html', encoding='utf-8').read()

# --- carve the source page ---------------------------------------------------
main_start = s.find('<main><div class="wrap">')
tail = s[s.find('<footer>'):]
h2s = [m.start() for m in re.finditer(r'<h2 class="rv">', s)]
bodies = {}
starts = [main_start] + h2s
# section bodies run from one h2 to the next h2 (or the FAQ/sources boundaries handled below)
order = [s[a:b] for a, b in zip(h2s, h2s[1:] + [len(s)])]
# name them by their leading number
sec = {}
for chunk in order:
    m = re.match(r'<h2 class="rv">(\d+)\.', chunk)
    if m:
        sec[int(m.group(1))] = chunk
    elif chunk.startswith('<h2 class="rv">أسئلة المسابح'):
        sec['faq'] = chunk
    elif chunk.startswith('<h2 class="rv">المصادر'):
        sec['src'] = chunk[:chunk.find('<div class="cta">')]
    elif chunk.startswith('<h2 class="rv">أقسام أخرى'):
        sec['secnav'] = chunk
assert len(sec) == 18, sorted(sec.keys(), key=str)

note = re.search(r'<div class="note">.*?</div>', sec[1], re.S).group(0)
sec[1] = sec[1].replace(note, '')

def strip_numbers(h):
    h = re.sub(r'<h2 class="rv">\d+\.\s*', '<h2 class="rv">', h)
    h = re.sub(r'<h3>\d+\.\d+\s*', '<h3>', h)
    return h

# --- page factory ------------------------------------------------------------
NAV = ('<header class="hdr" id="hdr"><div class="wrap bar"><a class="brand" href="/"><span class="dot"></span> معرض محمد رضا بركات</a>'
       '<nav><a href="/">الرئيسية</a><a href="/#aqsam">الأقسام</a><a href="/articles.html">مقالات ونصائح</a>'
       '<a href="/aleppo-ceramic-sanitary-ware.html">دليل المنتجات</a></nav></div></header>')

def page(slug, title, h1, desc, lead, hero, body, related):
    url = f'{BASE}/{slug}.html'
    rel = ''.join('<a href="/%s.html">%s<span class="k">%s</span></a>' % (r[0], r[1], r[2]) for r in related)
    rel += '<a href="/masabih-asila.html">أسئلة وأجوبة المسابح<span class="k">18 سؤالاً</span></a>'
    rel += '<a href="/masabih.html">كل أقسام دليل المسابح<span class="k">الصفحة الرئيسية</span></a>'
    ld1 = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "المسابح", "item": BASE + "/masabih.html"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}
    ld2 = {"@context": "https://schema.org", "@type": "TechArticle", "headline": h1, "description": desc,
           "inLanguage": "ar", "url": url, "mainEntityOfPage": url,
           "image": [BASE + hero[0]], "datePublished": "2026-12-31", "dateModified": "2026-12-31",
           "author": {"@type": "Organization", "name": "معرض محمد رضا بركات"},
           "publisher": {"@type": "Organization", "name": "معرض محمد رضا بركات", "url": BASE + "/",
                         "logo": {"@type": "ImageObject", "url": BASE + "/logo-emblem-transparent.png"}},
           "isPartOf": {"@id": BASE + "/masabih.html"}}
    webp = hero[0].rsplit('.', 1)[0] + '.webp'
    head = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{desc}">'
            f'<link rel="canonical" href="{url}"><meta name="robots" content="index, follow, max-image-preview:large">'
            '<meta property="og:type" content="article"><meta property="og:locale" content="ar_SY">'
            '<meta property="og:site_name" content="معرض محمد رضا بركات">'
            f'<meta property="og:title" content="{h1}"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{hero[0]}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{h1}">'
            f'<meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{BASE}{hero[0]}">'
            '<link rel="stylesheet" href="/site.css">'
            '<script type="application/ld+json">' + json.dumps(ld1, ensure_ascii=False) + '</script>'
            '<script type="application/ld+json">' + json.dumps(ld2, ensure_ascii=False) + '</script></head><body>')
    herohtml = ('<div class="hero"><picture><source srcset="%s" type="image/webp">'
                '<img src="%s" alt="%s" width="1200" height="800" fetchpriority="high" decoding="async"></picture>'
                '<div class="wrap in"><div class="crumb"><a href="/">الرئيسية</a> › <a href="/masabih.html">المسابح</a> › %s</div>'
                '<h1>%s</h1><p class="lead">%s</p></div></div>' % (webp, hero[0], hero[1], h1, h1, lead))
    main = ('<main><div class="wrap"><a class="hubb" href="/masabih.html">كل أقسام دليل المسابح ←</a>'
            '%s<div class="cta"><strong>تحتاج مواد مسبح؟</strong><br>بلاط المسابح والفسيفساء والبورسلان والجرانيت، واللواصق والروبات، ومواد العزل الإسمنتي وشرائط التقوية — '
            'معرض محمد رضا بركات، باب أنطاكية، حلب. الدوام من السبت إلى الخميس 9:00 صباحاً حتى 9:00 مساءً. واتساب: '
            '<a href="https://wa.me/963951473569"><span dir="ltr" style="unicode-bidi:isolate">0951 473 569</span></a></div>'
            '<h2 class="rv">اقرأ أيضاً في دليل المسابح</h2><div class="rel rv">%s</div></div></main>' % (body, rel))
    out = head + NAV + herohtml + main + tail
    i = out.find('<footer>')
    out = out[:i].replace(' — ', '، ') + out[i:]
    io.open(slug + '.html', 'w', encoding='utf-8').write(out)

PAGES = [
 ('masabih-marahil-al-amal', 'مراحل العمل في المسبح: من الحفر إلى أول تعبئة | معرض محمد رضا بركات',
  'مراحل العمل في المسبح: من الحفر إلى أول تعبئة',
  'مراحل تنفيذ المسبح بالترتيب: الحفر والتأسيس، الجسم الخرساني وقطع العبور، اللياسة، العزل، اختبار الغمر، البلاط، الكوبينغ، العدسات، التعبئة — معرض محمد رضا بركات، حلب.',
  'الترتيب في المسبح ليس تنظيماً بل شرطاً فنياً: كل مرحلة تُغلق على التي قبلها، وإذا تأخّرت مرحلة أو قُدّمت، تدفع الثمن في الطبقة التي فوقها. هذه المراحل السبع كما تُنفَّذ في المشاريع الجدّية، من الخليج إلى أوروبا، وماذا يُفحص في كل واحدة.',
  ('/new-swimming-pool-construction-shell-rebar.jpg', 'جسم مسبح خرساني مسلح أثناء التجهيز قبل العزل والبلاط'),
  [1, 2], [('masabih-azl', 'العزل المائي للمسبح', 'الوجهان والغمر'), ('masabih-tasrif', 'التصريف: سكمير وأوفرفلو', 'المناسيب'), ('masabih-mustawayat', 'مستويات الجودة', 'ممتاز ومتوسط ومنخفض')]),

 ('masabih-tasrif', 'التصريف في المسبح: سكمير أم أوفرفلو | معرض محمد رضا بركات',
  'التصريف في المسبح: سكمير أم أوفرفلو',
  'نظام التصريف في المسبح: منسوب الماء في السكمير 10 إلى 15 سم تحت الحافة، وسكمير لكل 25 إلى 40 م²، والأوفرفلو بخزان توازن 5 إلى 10% ودقة حافة 2 مم — معرض محمد رضا بركات، حلب.',
  'هذا القرار يُتخذ قبل الحفر، لأنه يحدد شكل الحافة وحجم الحفر ووجود خزان توازن من عدمه. والفرق ليس جمالياً فقط، بل في منسوب الماء وكفاءة سحب الأوساخ الطافية.',
  ('/new-pool-skimmer-water-level.jpg', 'فتحة سكمير مسبح ومنسوب الماء عند منتصفها'),
  [3], [('masabih-marahil-al-amal', 'مراحل العمل', 'من الحفر للتعبئة'), ('masabih-kobbing', 'الكوبينغ', 'الحافة والميل'), ('masabih-azl', 'العزل', 'الوجهان والغمر')]),

 ('masabih-azl', 'العزل المائي للمسبح: الأنظمة والوجهان واختبار الغمر | معرض محمد رضا بركات',
  'العزل المائي للمسبح: الأنظمة والوجهان واختبار الغمر',
  'العزل تحت بلاط المسبح: عزل إسمنتي مرن وجهان بسماكة 2 مم، شبكة وشرائط تقوية، اختبار غمر 24 إلى 72 ساعة، ومعايير ANSI A118.10 وA108.13 وASTM D5957 — معرض محمد رضا بركات، حلب.',
  'البلاط في المسبح ليس عازلاً، ولا يُحسب عازلاً في أي مرجع فني. العزل هو الطبقة التي تمنع الماء من الوصول إلى الخرسانة والحديد، وهو الذي يحدد إن كان المسبح سيعيش عشرين سنة أم سيبدأ بالتسريب من أول موسم.',
  ('/new-pool-cementitious-waterproofing-coating.jpg', 'عزل إسمنتي يُدهن على جسم مسبح خرساني قبل البلاط'),
  [4], [('masabih-balat-wa-lasiq', 'البلاط واللاصق', 'المواصفات'), ('masabih-marahil-al-amal', 'مراحل العمل', 'الترتيب'), ('articles/masabih-tasrib-masbih-qaim', 'تسريب مسبح قائم', 'التشخيص')]),

 ('masabih-balat-wa-lasiq', 'بلاط المسبح ولاصقه: المواصفات والاختيار | معرض محمد رضا بركات',
  'بلاط المسبح ولاصقه: المواصفات والاختيار',
  'بلاط المسبح: مجموعة BIa حسب EN 14411، انزلاق حافي C حسب DIN 51097، بورسلان أو فسيفساء، ولاصق C2TE S1 بتغطية كاملة — معرض محمد رضا بركات، حلب.',
  'البلاط في المسبح يُختار بثلاثة أرقام قبل اللون: امتصاص الماء، ومقاومة الانزلاق الحافي، وقدرة الفاصل على تحمّل الكلور. واللاصق الذي تحته لا يقل أهمية عن البلاط نفسه.',
  ('/pool-tiles-mosaic-waterline.jpg', 'فسيفساء مسبح عند خط الماء'),
  [5, 6], [('masabih-ruba-wa-fasil', 'الروبة وفواصل التمدد', 'الإيبوكسي'), ('masabih-azl', 'العزل', 'تحت البلاط'), ('masabih-kobbing', 'الكوبينغ', 'الحافة')]),

 ('masabih-ruba-wa-fasil', 'روبة المسبح وفواصل التمدد | معرض محمد رضا بركات',
  'روبة المسبح وفواصل التمدد',
  'روبة المسبح: إيبوكسي أم سمنتية محسّنة، عرض الفاصل 2 إلى 3 مم، وفواصل تمدد مرنة عند خط الماء والزوايا والكوبينغ — معرض محمد رضا بركات، حلب.',
  'الروبة تعمل تحت الماء ومعها كلور وأحياناً ملح، واختيارها قرار عمري لا قرار لوني. وفواصل التمدد شيء آخر تماماً، وخلطها بالروبة هو الخطأ الأشهر.',
  ('/new-grout-joint-widths-comparison.jpg', 'مقارنة عرض فواصل الروبة بين البلاطات'),
  [7], [('masabih-balat-wa-lasiq', 'البلاط واللاصق', 'C2TE S1'), ('masabih-kobbing', 'الكوبينغ', 'الفاصل خلفه'), ('masabih-siyana', 'الصيانة', 'الفواصل')]),

 ('masabih-kobbing', 'كوبينغ المسبح: العرض والميل والبروز | معرض محمد رضا بركات',
  'كوبينغ المسبح: العرض والميل والبروز',
  'كوبينغ المسبح: عرض يطابق الجدار (الشائع 30 سم)، سماكة 20 مم في البورسلان، ميل 2% نحو الخارج، بروز 2.5 إلى 5 سم، وفاصل مرن خلفه — معرض محمد رضا بركات، حلب.',
  'الكوبينغ ثلاث وظائف في قطعة واحدة: يحمي رأس الجدار، ويوفّر مقبضاً لليد، ويصرّف الماء إلى الخارج. أي قطعة لا تؤدي هذه الثلاثة ليست كوبينغ حتى لو بدت جميلة.',
  ('/pool-deck-pavers-on-pedestals-supplier.jpg', 'بلاط محيط مسبح وكوبينغ حافة'),
  [8], [('masabih-ruba-wa-fasil', 'الروبة وفواصل التمدد', 'المرونة'), ('masabih-mantaqa', 'المنطقة المحيطة', 'التصريف'), ('masabih-balat-wa-lasiq', 'البلاط', 'الانزلاق')]),

 ('masabih-idaa', 'إنارة المسبح: العدسة والنيتش والعزل | معرض محمد رضا بركات',
  'إنارة المسبح: العدسة والنيتش والعزل',
  'إنارة المسبح: نيتش محكم، 12 فولت عبر محوّل أمان، IP68، تأريض ربطي، شريط تقوية وحلقة إحكام حول الحلق، والعدسة 45 سم تحت منسوب الماء — معرض محمد رضا بركات، حلب.',
  'عدسة الإنارة ليست قطعة تُلصق على الجدار: هي نيتش يغمره الماء سنين، وإحكامه أول شرط قبل الجهد واللون. وأكثر تسريبات المسابح تبدأ من حلق نيتش أُهمل.',
  ('/new-pool-stainless-steel-316-ladder-light.jpg', 'عدسة إنارة مسبح وسلّم ستانلس'),
  [9], [('masabih-azl', 'العزل', 'الشرائط'), ('masabih-maadin', 'السلالم والمعدن', 'ستانلس 316'), ('masabih-siyana', 'الصيانة', 'الفحص الموسمي')]),

 ('masabih-maadin', 'السلالم والدرابزين والستانلس في المسبح | معرض محمد رضا بركات',
  'السلالم والدرابزين والستانلس في المسبح',
  'معدن المسبح: ستانلس 316 لا 304، مثبتات ستانلس وأكواب عزل تمنع التآكل الغلفاني، وتأريض ربطي لكل معدن قرب الحوض — معرض محمد رضا بركات، حلب.',
  'كل قطعة معدنية في المسبح تعمل في ماء مكلور: السلّم، الدرابزين، حلق العدسة، شبك السكمير. والدرجة التي تنجح هي 316، لا 304، والفرق يظهر بقعاً بنّية على البلاط.',
  ('/pool-suction-drain-cover-safety-grate.jpg', 'شبك معدني لمصرف مسبح'),
  [10], [('masabih-idaa', 'الإنارة والنيتش', 'الجهد والعزل'), ('masabih-siyana', 'الصيانة', 'الفحص'), ('masabih-mustawayat', 'مستويات الجودة', 'الجدول')]),

 ('masabih-mantaqa', 'المنطقة المحيطة بالمسبح: البلاط والتصريف | معرض محمد رضا بركات',
  'المنطقة المحيطة بالمسبح: البلاط والتصريف',
  'بلاط محيط المسبح: خشن مطفي أو بورسلان 20 مم على قواعد، تصريف تحت البلاط، وفاصل يمنع رجوع ماء المشي إلى الحوض — معرض محمد رضا بركات، حلب.',
  'البلاط حول المسبح يستقبل ماء الأقدام والرشّ والشمس. هنا ينجح البلاط الخشن المطفي أو النظام المفكوك على قواعد، ويفشل المصقول في أول صيف.',
  ('/pool-edge-slip-resistant-tiles-barefoot.jpg', 'بلاط حافة مسبح مقاوم للانزلاق'),
  [11], [('masabih-kobbing', 'الكوبينغ', 'الحافة'), ('masabih-balat-wa-lasiq', 'البلاط', 'الانزلاق'), ('masabih-tasrif', 'التصريف', 'المناسيب')]),

 ('masabih-mustawayat', 'مستويات جودة المسبح: ممتاز ومتوسط ومنخفض | معرض محمد رضا بركات',
  'مستويات جودة المسبح: ممتاز ومتوسط ومنخفض',
  'جدول مستويات تنفيذ المسبح: الجسم والعزل والبلاط واللاصق والروبة والكوبينغ والمعدن، بثلاثة مستويات قابلة للكتابة في العقد والفحص في الاستلام — معرض محمد رضا بركات، حلب.',
  'هذا الجدول خلاصة الدليل كله، مكتوباً كما يُطلب في العقد أو يُفحص في الاستلام. المستوى الممتاز هو ما تطلبه في مسبح تريد أن يعيش عشرين سنة، والمنخفض هو ما يُنفَّذ فعلاً ويظهر عطبه بعد موسمين.',
  ('/pool-edge-slip-resistant-tiles-barefoot.jpg', 'بلاط مسبح بمواصفات عالية عند الحافة'),
  [12], [('masabih-azl', 'العزل', 'الوجهان'), ('masabih-balat-wa-lasiq', 'البلاط واللاصق', 'المواصفات'), ('masabih-suq', 'السوق المحلي', 'ما يُطلب خصيصاً')]),

 ('masabih-siyana', 'صيانة بلاط المسبح والفواصل والأخطاء الشائعة | معرض محمد رضا بركات',
  'صيانة بلاط المسبح والفواصل والأخطاء الشائعة',
  'صيانة بلاط المسبح: كيمياء ماء متوازنة (كلور 1-3، حموضة 7.2-7.6، قلوية 80-120)، فرشاة أسبوعية، تنظيف الفواصل بمنظف متعادل، وأخطاء تُشخَّص بعد سنة — معرض محمد رضا بركات، حلب.',
  'أكثر ما يقتل بلاط المسابح ليس البلاط، بل كيمياء الماء والفواصل المتروكة. وهذه قائمة الأعراض التي تُشخَّص بعد سنة، مع سبب كل واحد منها.',
  ('/pool-water-chemistry-ph-chlorine-test.jpg', 'اختبار درجة الحموضة والكلور لماء مسبح'),
  [13, 14], [('masabih-ruba-wa-fasil', 'الروبة وفواصل التمدد', 'الإيبوكسي'), ('masabih-idaa', 'الإنارة', 'النيتش'), ('articles/masabih-tarmim-masbih-qadim', 'ترميم مسبح قديم', 'القرار')]),

 ('masabih-suq', 'السوق المحلي لمواد المسابح: ما يتوفر وما يُطلب | معرض محمد رضا بركات',
  'السوق المحلي لمواد المسابح: ما يتوفر وما يُطلب',
  'مواد المسابح في السوق السوري: بورسلان وسيراميك وفسيفساء ولواصق وروبات وعزل إسمنتي متوفرة، وما يُطلب خصيصاً: BIa وإيبوكسي وكوبينغ وقطع عبور وستانلس 316 — معرض محمد رضا بركات، حلب.',
  'الفرق بين مسبح يعيش ومسبح يُرمَّم ليس في «الخبرة» بل في أن المواصفة تُكتب ويُطلب إثباتها. وهذا ما يمكن أن يُشترى محلياً وما يجب أن يُطلب بالاسم.',
  ('/large-format-porcelain-slab-160x320-showroom.jpg', 'ألواح بورسلان كبيرة في معرض محمد رضا بركات'),
  [15], [('masabih-mustawayat', 'مستويات الجودة', 'الجدول'), ('masabih-balat-wa-lasiq', 'البلاط واللاصق', 'المواصفات'), ('masabih-masadir', 'المصادر', 'المراجع')]),

 ('masabih-masadir', 'مصادر دليل المسابح ومراجعه | معرض محمد رضا بركات',
  'مصادر دليل المسابح ومراجعه',
  'مراجع دليل المسابح: LATICRETE وMAPEI وأكواد ISPSC وMAHC وتصنيفا EN 14411 وDIN 51097 ومراجع خليجية من دبي والسعودية وقطر — معرض محمد رضا بركات، حلب.',
  'كل رقم في هذا الدليل يمكن تتبعه إلى مرجع. هذه هي المراجع التي بُني عليها، عالمية وإقليمية، حتى يستطيع المهندس أن يعود إليها بنفسه.',
  ('/showroom-aisle.jpg', 'ممر في معرض محمد رضا بركات'),
  ['src'], [('masabih-mustawayat', 'مستويات الجودة', 'الجدول'), ('masabih', 'كل أقسام دليل المسابح', 'الصفحة الرئيسية')]),
]

for slug, title, h1, desc, lead, hero, secs, related in PAGES:
    body = ''.join(strip_numbers(sec[n]) if isinstance(n, int) else sec[n] for n in secs)
    page(slug, title, h1, desc, lead, hero, body, related)

# --- the hub -----------------------------------------------------------------
arts = json.load(io.open('_build/new22.json', encoding='utf-8'))
cards = ''.join('<a href="/%s.html">%s<span class="k">%s</span></a>' % (p[0], p[2], p[4]) for p in PAGES)
hub = io.open('_build/masabih_hub.html', encoding='utf-8').read()
io.open('masabih.html', 'w', encoding='utf-8').write(hub)
print('sections written:', len(PAGES), 'articles:', len(arts))
