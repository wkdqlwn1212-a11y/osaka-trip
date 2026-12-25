import re,json,html,time,urllib.request
UA={'User-Agent':'Mozilla/5.0 (compatible; trip-planner)'}
tx=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
L=json.load(open('law.json'));n0=len(L)
for i in('1535906','1535191','1535377','1535583','1535907','1535908'):
    u=f'https://www.lawson.co.jp/recommend/new/list/{i}_5162.html'
    s=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25).read().decode('utf8','replace');open(f'p/lawnew_{i}.html','w').write(s);time.sleep(1.2)
    h=[tx(x) for x in re.findall(r'<h[12][^>]*>(.*?)</h[12]>',s,re.S)]
    k=0
    for m in re.finditer(r'<a href="(/recommend/original/detail/(\d+)_\d+\.html)">(.*?)</a>',s,re.S):
        b=m[3];t=re.search(r'class="ttl">(.*?)</p>',b,re.S);p=re.search(r'([\d,]+)\s*</span>\s*<span>円|class="price">.*?([\d,]+)',b,re.S);l=re.search(r'class="ico_new">(.*?)</p>',b,re.S)or re.search(r'(\d+月\d+日[^<]*)',b)
        if not t:continue
        k+=1
        pr=int(((p[1] or p[2]) if p else '0').replace(',',''))
        if m[2] in L:L[m[2]]['w']=i
        else:L[m[2]]=dict(n=tx(t[1]),p=pr,l=tx(l[1]) if l else '',r='',c=['new'],u='https://www.lawson.co.jp'+m[1],w=i)
    d=sorted(set(re.findall(r'\d+月\d+日',s)));print(i,h[:3],k,d)
json.dump(L,open('law.json','w'),ensure_ascii=False,indent=0);print(n0,len(L))
