import json,glob,os,sys
only=sys.argv[1:] 
for f in sorted(glob.glob('/tmp/ag2/r2/*.json')):
    n=os.path.basename(f)[:-5]
    if only and n not in only:continue
    t=open(f,encoding='utf8').read()
    try:
        d=json.loads(t);d=d if isinstance(d,list) else d.get('items') or [d]
    except Exception:
        d=[]
        for l in t.splitlines():
            l=l.strip().rstrip(',')
            if l.startswith('{'):
                try:d.append(json.loads(l))
                except Exception:print('깨진 줄',l[:80])
    print('==',n,len(d))
    for x in d:
        if 'topic' in x:print(' ',x.get('lv'),'|',x.get('day'),'|',x['topic'],'| 지금:',str(x.get('now'))[:140],'| 새:',str(x.get('new'))[:260],'| 근거:',str(x.get('why'))[:170],'|',x.get('sure'),'|',' '.join(map(str,x.get('src') or []))[:160])
        else:print(' ',x.get('lv'),'|',x.get('kind'),x.get('store',''),'|',x.get('name'),'|',x.get('ja'),'|',x.get('yen'),x.get('krw'),'|',str(x.get('memo') or x.get('why'))[:150],'|',x.get('warn',''),'|',x.get('where',''),'|',x.get('n'),x.get('date'),'|',' '.join(map(str,x.get('src') or []))[:120])
