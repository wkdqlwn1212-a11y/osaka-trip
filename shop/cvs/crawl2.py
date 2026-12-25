import re,time,json,sys,urllib.request,threading,html,os
UA={'User-Agent':'Mozilla/5.0 (compatible; trip-planner)'}
D='/tmp/cvs/p/'
def get(u,h):
    fn=D+h+'_'+re.sub(r'[^A-Za-z0-9]+','_',u.split('//',1)[1])[-110:]+'.html'
    if os.path.exists(fn):return open(fn,encoding='utf8',errors='replace').read()
    for t in range(2):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30);s=r.read().decode('utf8','replace');break
        except Exception as e:
            s='';err=str(e);print('ERR',u,err,flush=True)
            if '403' in err or '429' in err:return ''
            time.sleep(4)
    if s:open(fn,'w',encoding='utf8').write(s)
    time.sleep(1.1);return s
tx=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
OUT={}
def sej():
    o={};B='https://www.sej.co.jp';cats=set();top=['onigiri','sushi','bento','sandwich','bread','donut','men','pasta','gratin','dailydish','salad','sweets','ice_cream','hotsnack','oden','chukaman','sevencafe','frozen_foods','7premium','thisweek','nextweek']
    def parse(s,c):
        n=0
        for m in re.finditer(r'<div class="list_inner -item-code-(\d+)">(.*?)<!-- list_inner -->',s,re.S):
            b=m[2];t=re.search(r'item_ttl">(.*?)</div>',b,re.S);p=re.search(r'税込([\d.,]+)円',b);l=re.search(r'item_launch">(.*?)</div>',b,re.S);r=re.search(r'item_region">(.*?)</div>',b,re.S)
            if not t:continue
            o.setdefault(m[1],dict(n=tx(t[1]),p=float(p[1].replace(',','')) if p else 0,l=tx(l[1]) if l else '',r=tx(r[1]).replace('販売地域：','').strip() if r else '',c=[],u=f'{B}/products/a/item/{m[1]}/'))['c'].append(c);n+=1
        return n
    for c in top:
        s=get(f'{B}/products/a/{c}/','sej');parse(s,c)
        for x in re.findall(r'href="(/products/a/cat/\d+/)"',s):cats.add((x,c))
        if c in('thisweek','nextweek'):
            s=get(f'{B}/products/a/{c}/area/kinki/','sej');parse(s,c)
            for pg in range(2,6):
                if f'/kinki/{pg}/' in s:pass
    seen=set()
    for x,c in sorted(cats):
        if x in seen:continue
        seen.add(x)
        for pg in range(1,6):
            s=get(f'{B}{x}kinki/{pg}/l100/','sej');n=parse(s,c)
            if n<100:break
    for c in top:
        if c in('thisweek','nextweek'):continue
        for u in(f'{B}/products/a/{c}/kinki/',f'{B}/products/a/{c}/kinki/1/l100/'):
            s=get(u,'sej');print(c,parse(s,c),flush=True)
    OUT['S']=o;json.dump(o,open('/tmp/cvs/sej.json','w'),ensure_ascii=False,indent=0);print('sej',len(o),flush=True)
def law():
    o={};B='https://www.lawson.co.jp';s=get(B+'/recommend/original/','law');cats=sorted(set(re.findall(r'href="(/recommend/original/[a-z]+/(?:[a-z]+/|index\.html)?)"',s)));done=set()
    while cats:
        c=cats.pop(0)
        if c in done or '/detail/' in c:continue
        done.add(c);s=get(B+c,'law')
        for x in set(re.findall(r'href="(/recommend/original/[a-z]+/(?:[a-z]+/|index\.html)?)"',s)):
            if x not in done:cats.append(x)
        for m in re.finditer(r'<li><a href="(/recommend/original/detail/(\d+)_\d+\.html)">(.*?)</a></li>',s,re.S):
            b=m[3];t=re.search(r'class="ttl">(.*?)</p>',b,re.S);p=re.search(r'class="price">.*?<span>([\d,]+)</span>',b,re.S);l=re.search(r'class="ico_new">(.*?)</p>',b,re.S);r=re.search(r'smalltxt[^>]*>(.*?)</div>',b,re.S)
            if t:o.setdefault(m[2],dict(n=tx(t[1]),p=int(p[1].replace(',','')) if p else 0,l=tx(l[1]) if l else '',r=tx(r[1]) if r else '',c=[],u=B+m[1]))['c'].append(c.split('original/')[1])
    OUT['L']=o;json.dump(o,open('/tmp/cvs/law.json','w'),ensure_ascii=False,indent=0);print('law',len(o),len(done),flush=True)
def fam():
    o={};B='https://www.family.co.jp/goods/';top=['omusubi','obento','sushi','sandwich','bread','noodle','pasta','salad','deli','chilleddaily','dessert','ice','friedfoods','chukaman','oden','cafe','cw','famimaru','frozen_foods','baked_sweets','snack','drink','alcohol','processed_foods','goyoyakubento','daily_necessities','cosmetics','newgoods','newgoods/lastweek','newgoods/nextweek']
    for c in top:
        s=get(B+c+'.html','fam')
        for m in re.finditer(r'<input type="hidden" name="metaData" value="([^"]*)">\s*<a href="(https://www\.family\.co\.jp/goods/[a-z_]+/(\d+)\.html)"[^>]*>(.*?)</a>(.*?)</li>',s,re.S):
            b=m[4];t=re.search(r'infoset3-name">(.*?)</p>',b,re.S);p=re.search(r'税込([\d,]+)円',b);pp=re.search(r'([\d,]+)円',tx(b));r=re.search(r'infoset3-notes">(.*?)</p>',m[5],re.S);l=re.search(r'infoset3-date[^>]*>(.*?)</p>',b+m[5],re.S)
            if t:o.setdefault(m[3],dict(n=tx(t[1]),p=int(p[1].replace(',','')) if p else (int(pp[1].replace(',','')) if pp else 0),l=tx(l[1]) if l else '',r=tx(r[1]).replace('発売地域：','').strip() if r else '',k=int('kansai' in m[1]),w=(re.findall(r'(thisWeek|nextWeek|lastWeek)',m[1]) or [''])[0],c=[],u=m[2]))['c'].append(c)
    OUT['F']=o;json.dump(o,open('/tmp/cvs/fam.json','w'),ensure_ascii=False,indent=0);print('fam',len(o),flush=True)
T=[threading.Thread(target=f) for f in(sej,)]
[t.start() for t in T];[t.join() for t in T];print('done')
