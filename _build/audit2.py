import json, re

rows = json.load(open('/tmp/audit2.json', encoding='utf-8'))
TOPIC = {
 'عزل': 'waterproof|membrane|insulation|azl|xps|eps|bitumen|seal',
 'تراس': 'terrace|outdoor|patio|deck|paving|paver',
 'بلاط': 'tile|siramik|ceramic|porcelain|balat',
 'بورسلان': 'porcelain|porsalan|slab',
 'جرانيت': 'granite|ghranit|marble|quartz|kwartz|stone',
 'خلاط': 'mixer|faucet|khallat|tap|cartridge|aerator',
 'دش': 'shower|dush|rain|head|tray|bikadush|glass',
 'مغسلة': 'basin|washbasin|maghsala|vanity',
 'تواليت': 'toilet|wc|tawalit|bidet',
 'مرآة': 'mirror|maraya|led',
 'حوض': 'sink|hawd|undermount|topmount',
 'صرف': 'drain|waste|pipe|soil|tasis|slope|ppr',
 'لاصق': 'adhesive|lasiq|glue|mortar|grout|roba',
 'روبة': 'grout|roba|joint|epoxy',
 'مسبح': 'pool|masbih|filter|pump|chlorine',
 'شفاط': 'hood|shaffat|duct|extract',
 'خزانة': 'cabinet|khazana|vanity',
 'إكسسوار': 'accessor|iksaswarat|rail|holder',
 'قياس': 'measure|tape|qees|size|dimension|level',
 'تركيب': 'install|tarkib|fit|fix|mount',
 'سلامة': 'slip|anti-slip|safety|aman|grip',
 'كيمياء': 'chlorine|ph|chemistry|clean|maintenance',
}


def topics(t):
    t = (t or '').lower()
    return {k for k, v in TOPIC.items() if any(w in t for w in v.split('|'))}


unlabeled = []
mismatch = []
total = 0
for r in rows:
    for fg in r['figs']:
        if fg['kind'] == 'none':
            continue
        total += 1
        cap = fg['cap']
        if cap and 'صورة توضيحية' not in cap:
            unlabeled.append((r['slug'], fg['src'] or '(svg)', cap[:70]))
        st = topics(fg['sec'])
        it = topics(fg['src'] + ' ' + fg['alt'] + ' ' + cap)
        if st and it and not (st & it):
            mismatch.append((r['slug'], fg['sec'], fg['src'] or '(svg)', cap[:60]))
print('total inline figures:', total)
print('unlabeled (no «صورة توضيحية»):', len(unlabeled))
for x in unlabeled:
    print('  ', x)
print()
print('mismatch candidates:', len(mismatch))
for x in mismatch:
    print('  ', x)
