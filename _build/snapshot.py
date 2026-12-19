import re,json,glob,os
def txt(s): return re.sub(r'<[^>]+>','',s).strip()
hubs={}
for f in sorted(glob.glob('articles/hub-*.html')):
    h=open(f,encoding='utf-8').read()
    key=os.path.basename(f)[:-5]
    title=re.search(r'<title>(.*?)</title>',h).group(1)
    desc=re.search(r'<meta name="description" content="(.*?)">',h).group(1)
    hero=re.search(r'<div class="hero"><picture>(?:<source srcset="([^"]+)"[^>]*>)?<img src="([^"]+)" alt="([^"]*)"',h)
    lead=re.search(r'<p class="lead">(.*?)</p>',h,re.S)
    sec=re.search(r'<a class="hubb" href="([^"]+)">(.*?)</a>',h,re.S)
    m=re.search(r'<div class="rel rv">(.*?)</div>',h,re.S)
    rel=re.findall(r'<a href="(/articles/[^"]+\.html)">(.*?)(?:<span class="k">(.*?)</span>)?</a>',m.group(1),re.S) if m else []
    hubs[key]=dict(title=title,desc=desc,hero_webp=hero.group(1) if hero and hero.group(1) else '',
        hero_jpg=hero.group(2) if hero else '', hero_alt=hero.group(3) if hero else '',
        lead=txt(lead.group(1)) if lead else '',
        section_page=sec.group(1) if sec else '', section_label=txt(sec.group(2)).replace('صفحة القسم:','').replace('←','').strip() if sec else '',
        articles=[dict(href=a[0],title=txt(a[1]),sub=txt(a[2]) if a[2] else '') for a in rel])
h=open('articles.html',encoding='utf-8').read()
cards=re.findall(r'<article class="card"><h3><a href="(/articles/hub-[^"]+)">(.*?)</a></h3><p>(.*?)</p>',h,re.S)
json.dump(dict(hubs=hubs,cards=[dict(href=a,label=txt(b),desc=txt(c)) for a,b,c in cards]),open('_build/data.json','w'),ensure_ascii=False,indent=1)
for k,v in hubs.items(): print(k,'|',v['section_page'],'|',len(v['articles']),'|',v['hero_jpg'],'|',[a['href'] for a in v['articles']])
