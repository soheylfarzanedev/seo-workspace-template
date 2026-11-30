#!/usr/bin/env python3
"""Crawl all sitemap URLs of a site and write a per-page SEO matrix + internal link graph.
Usage: crawl_site.py https://example.com out_dir   (stdlib only)"""
import sys,re,csv,urllib.request,urllib.parse,collections,html
from concurrent.futures import ThreadPoolExecutor
base=sys.argv[1].rstrip('/'); out=sys.argv[2]; host=urllib.parse.urlparse(base).netloc
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'seo-audit'}),timeout=30).read().decode('utf8','ignore')
def sm(u):
    x=get(u); subs=re.findall(r'<loc>([^<]+\.xml)</loc>',x)
    return [y for s in subs for y in sm(s)] if subs else re.findall(r'<loc>([^<]+)</loc>',x)
urls=sorted(set(sm(base+'/sitemap_index.xml')))
def page(u):
    try:
        h=get(u)
    except Exception as e: return u,None,str(e)
    return u,h,''
rows=[];links={}
with ThreadPoolExecutor(6) as ex: res=list(ex.map(page,urls))
strip=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
norm=lambda u:urllib.parse.unquote(u.split('#')[0].split('?')[0]).rstrip('/')
for u,h,err in res:
    if h is None: rows.append([urllib.parse.unquote(u),'ERR',err]+['']*10);continue
    g=lambda p:(re.search(p,h,re.S) or [None,''])[1]
    main=re.sub(r'<(header|footer|nav)\b.*?</\1>','',h,flags=re.S)
    body=re.sub(r'<(script|style)\b.*?</\1>','',main,flags=re.S)
    ls={norm(urllib.parse.urljoin(u,a)) for a in re.findall(r'<a [^>]*href=["\']([^"\']+)',main)}
    ls={l for l in ls if urllib.parse.urlparse(l).netloc==host and not re.search(r'/(wp-|feed|tag/|category/)|\.(jpg|png|webp|pdf|mp4)$',l)}
    links[norm(u)]=ls
    rows.append([norm(u),200,strip(g(r'<title>(.*?)</title>')),len(strip(g(r'<meta name="description" content="([^"]*)"'))),
      len(re.findall(r'<h1\b',h)),strip(g(r'<h1[^>]*>(.*?)</h1>'))[:80],len(re.findall(r'<h2\b',h)),len(strip(body).split()),
      norm(g(r'rel="canonical" href="([^"]*)"')),g(r'<meta name="robots" content="([^"]*)"'),len(re.findall(r'<img\b',h)),len(re.findall(r'application/ld\+json',h)),len(ls)])
inc=collections.Counter(t for s,ts in links.items() for t in ts if t!=s)
for r in rows:
    r.append(inc.get(r[0],0))
H=['url','status','title','meta_desc_len','h1_count','h1','h2_count','words','canonical','robots','imgs','jsonld_blocks','out_internal','in_internal']
w=csv.writer(open(out+'/pages-crawl.csv','w',encoding='utf8',newline=''));w.writerow(H);w.writerows(rows)
w=csv.writer(open(out+'/internal-link-graph.csv','w',encoding='utf8',newline=''));w.writerow(['source','target'])
for s,ts in links.items():
    for t in sorted(ts):
        if t!=s: w.writerow([s,t])
print(len(rows),'pages')
