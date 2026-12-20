import json, os
from PIL import Image, ImageDraw

rows = json.load(open('/tmp/audit2.json', encoding='utf-8'))
seen = []
for r in rows:
    for fg in r['figs']:
        if fg['kind'] == 'none' or not fg['src']:
            continue
        if fg['cap'] and 'صورة توضيحية' not in fg['cap']:
            p = fg['src'].lstrip('/')
            if os.path.exists(p) and p not in [s[0] for s in seen]:
                seen.append((p, r['slug'], fg['cap'][:60]))
print('unique unlabeled images:', len(seen))
CW, CH = 300, 230
for s in range(0, len(seen), 24):
    chunk = seen[s:s + 24]
    sheet = Image.new('RGB', (6 * CW, 4 * (CH + 16)), 'white')
    d = ImageDraw.Draw(sheet)
    for i, (p, slug, cap) in enumerate(chunk):
        im = Image.open(p).convert('RGB')
        im.thumbnail((CW - 6, CH - 6))
        x = (i % 6) * CW
        y = (i // 6) * (CH + 16)
        sheet.paste(im, (x + 3, y + 3))
        d.text((x + 4, y + CH + 1), p[:40], fill='black')
    out = '/downloads/unlabeled%d.jpg' % ((s // 24) + 1)
    sheet.save(out, quality=85)
    print(out, len(chunk))
open('/tmp/unlabeled.txt', 'w').write('\n'.join('%s\t%s\t%s' % x for x in seen))
