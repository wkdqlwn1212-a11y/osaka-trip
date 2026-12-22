import json
P='/home/claude/osaka-trip/plan/data/'
G=json.load(open(P+'guide.json'));PS=json.load(open(P+'plans.json'));RT=json.load(open(P+'routes.json'))
p=PS['plans'][PS['cur']];p=json.loads(p) if isinstance(p,str) else p
print(PS['cur'],PS['ts'],p.get('names'))
L=RT['legs']
def mn(l):
    if not l:return 0
    if l.get('min') is not None:return l['min']
    m=l['m']
    return l['len']/70 if m=='walk' else l['len']/300+5 if m=='bus' else l['len']/(1000 if l['len']>10000 else 500)+4
hm=lambda m:f"{int(round(m))//60%24}:{int(round(m))%60:02d}"
st=G['st']['p'];sk=[v for v in st if v.get('c')=='sk']
print('st keys',set(k for v in sk for k in v))
for di,d in enumerate(p['days']):
    print('=====',di+1);c=None
    for i,a in enumerate(d):
        s=max(a['lockT'],c or 0) if a.get('lock') and a.get('lockT') is not None else (c if c is not None else 480)
        tr=sum(mn(L.get(x)) for x in a.get('legs',[]) if x in L);c=s+tr+(a.get('dw') or 0)
        q=G['g'].get(a.get('gid'),{})
        m=[x for x in G['meal'] if x['d']==di and x['g']==a.get('gid')]
        k=[v for v in sk if v.get('g')==a.get('gid')]
        sh=[s2 for s2 in G['shop'] if s2['k'] in (q.get('sh') or [])]
        print(f"{i:2d} {hm(s)}>{hm(s+tr)}~{hm(c)} {a.get('gid')} [{a.get('at')}] {a['ti']} | {q.get('y')} | {a.get('d','')[:70]}")
        for x in m:print('      밥' if x['k']=='밥' else '      간식',x['n'],'|',x['r'],'|',x['y'],'|',x['o'],'|x',x['x'])
        for v in k:print('      길',v['n'],'|',v.get('s'),'|',v.get('y'),'|',v.get('xz'))
        for s2 in sh:
            print('      살',s2['k'],s2['n'],s2.get('g'),'m',s2.get('m'),[ (r[1],r[3],r[5]) for r in s2['b']])
