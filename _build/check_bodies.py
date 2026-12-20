import json, re, os

new = []
for f in ['_build/new.json', '_build/new2.json', '_build/new3.json']:
    if os.path.exists(f):
        new += json.load(open(f))
print('articles from build:', len(new))
diff = 0
for a in new:
    slug = a['slug']
    bp = '_build/bodies/%s.html' % slug
    body = open(bp, encoding='utf-8').read() if os.path.exists(bp) else ''
    page = open('articles/%s.html' % slug, encoding='utf-8').read()
    bs = set(re.findall(r'<img[^>]*src="([^"]+)"', body))
    ps = set(re.findall(r'<img[^>]*src="([^"]+)"', page))
    ps.discard(a['hero'][0])
    if bs != ps:
        diff += 1
        print('DIFF', slug, '| only in page:', sorted(ps - bs)[:5], '| only in body:', sorted(bs - ps)[:5])
print('pages differing:', diff)
