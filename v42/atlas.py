# 오사카 전체 지도 자료 묶기: 면 · 선(adm/geo.pkl) + 명소(atlas_d.py) → guide.json 의 at · zn(oo, a1~a9)
import json,pickle,math
from collections import defaultdict,Counter
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union,polygonize,substring
from shapely.strtree import STRtree
import shapely
import atlas_d
from atlas_g import WK,MK
D='/home/claude/v42/adm/';A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def enc(a):
  o=[]
  for v in a:
    v=(-v-1)*2+1 if v<0 else v*2
    while 1:
      b=v&31;v>>=5;o.append(A64[b|(32 if v else 0)])
      if not v:break
  return ''.join(o)
XZ=lambda la,lo:[round((lo-135.5)*91553),round(-(la-34.67)*110950)]
DETAIL={'2-2':('cas','성 안 구역마다'),'3-1':('sns','거리마다 가게까지'),'3-2':('sns','거리마다 가게까지'),'3-3':('dot','골목마다 가게까지'),'3-4':('nmb','골목마다 가게까지'),'3-5':('nmb','골목마다 가게까지'),'4-2':('ten','거리마다 가게까지'),'5-1':('usj','구역마다 탈것과 먹을 것까지')}
# 권역 이름표 자리 (바다나 강을 피해 손으로)
LBL={'1':(900,-6300),'2':(4300,-1700),'3':(-900,420),'4':(2350,2700),'5':(-3300,1500),'6':(2700,5000),'7':(1500,-17500),'8':(11500,3500),'9':(-5200,20500)}
def geo(D=D,NM={**MK,**WK}):
  G,arcs,F=pickle.load(open(D+'geo.pkl','rb'));sea,L0=pickle.load(open(D+'sea.pkl','rb'))
  ids=sorted(G,key=lambda k:(k[0],k));mask=sea.buffer(-25).union(L0.buffer(-3))
  # 1) 선을 바다 안 · 밖으로 자르고 2m 눈금으로
  P=[]
  for a,b,l in arcs:
    za,zb=a[:1],b[:1];sa,sb=a.split('|')[0],b.split('|')[0];t=3 if not a or not b or za!=zb else 2 if sa!=sb else 1
    m=mask if a and b else sea.buffer(30).union(L0.buffer(5));cut=[0,l.length]
    if l.intersects(m):
      d=l.difference(m)
      for g in (d.geoms if hasattr(d,'geoms') else [d]):
        if g.is_empty:continue
        for p in(g.coords[0],g.coords[-1]):cut.append(l.project(Point(p)))
    cut=sorted(cut);c2=[cut[0]]
    for c in cut[1:]:
      if c-c2[-1]>12:c2.append(c)
    if len(c2)<2:c2=[0,l.length]
    c2[-1]=l.length
    for u,v in zip(c2,c2[1:]):
      s=substring(l,u,v);on=not m.contains(s.interpolate(.5,normalized=True));q=[]
      for x,z in s.coords:
        p=(round(x/2),round(z/2))
        if not q or q[-1]!=p:q.append(p)
      if len(q)>1:P.append([t if on else 0,q])
  # 줄이면서 서로 스친 선은 만나는 점을 만들어 다시 이어요: 점과 점 사이(변)로 풀었다가 갈림점 사이를 한 줄로
  NL=shapely.unary_union([LineString(q) for t,q in P],grid_size=1.0);TT=STRtree([LineString(q) for t,q in P]);ed={}
  for g in (NL.geoms if hasattr(NL,'geoms') else [NL]):
    c=[(round(x),round(z)) for x,z in g.coords];m=TT.nearest(g.interpolate(.5,normalized=True));t=P[m][0]
    for a,b in zip(c,c[1:]):
      if a!=b:ed[(a,b) if a<b else (b,a)]=t
  nb=defaultdict(list)
  for (a,b),t in ed.items():nb[a].append((b,t));nb[b].append((a,t))
  J={p for p,v in nb.items() if len(v)!=2 or v[0][1]!=v[1][1]};done=set();P=[];ek=lambda a,b:(a,b) if a<b else (b,a)
  def walk(a,b):
    q=[a,b];t=ed[ek(a,b)];done.add(ek(a,b))
    while q[-1] not in J and q[-1]!=q[0]:
      n=next((c for c,_ in nb[q[-1]] if c!=q[-2]),None)
      if n is None or ek(q[-1],n) in done:break
      done.add(ek(q[-1],n));q.append(n)
    P.append([t,q])
  for p in sorted(J):
    for c,_ in nb[p]:
      if ek(p,c) not in done:walk(p,c)
  for a,b in sorted(ed):
    if (a,b) not in done:walk(a,b)
  # 2) 면을 선 번호로
  E={}
  for i,(t,q) in enumerate(P):
    for j,(a,b) in enumerate(zip(q,q[1:])):E.setdefault((a,b),(i,0));E.setdefault((b,a),(i,1))
  R=[p for p in polygonize(unary_union([LineString(q) for t,q in P]))];T=STRtree([G[k] for k in ids]);own=defaultdict(list)
  for p in R:
    p2=shapely.transform(p,lambda c:c*2);h=Counter({ids[j]:G[ids[j]].intersection(p2).area for j in T.query(p2)})
    if h and h.most_common(1)[0][1]>.4*p2.area:own[h.most_common(1)[0][0]].append(p)
  miss=[k for k in ids if k not in own]
  if miss:raise SystemExit(f'면이 없음 {miss}')
  def ring(r):
    cs=[(round(x),round(z)) for x,z in r.coords][:-1];n=len(cs);o=[];st=None
    ref=[E.get((cs[i],cs[(i+1)%n])) for i in range(n)]
    if None in ref:return None
    k=next((i for i in range(n) if ref[i]!=ref[i-1]),0)
    for i in range(n):
      x=ref[(k+i)%n]
      if not o or o[-1]!=x:o.append(x)
    if len(o)>1 and o[0]==o[-1]:o.pop()
    return [i*2+d for i,d in o]
  # 3) 이웃과 다른 짙기
  sub=defaultdict(list)
  for k in ids:sub[k.split('|')[0]].append(k)
  U={s:unary_union([G[k] for k in v]) for s,v in sub.items()};shade={}
  for s in sorted(U,key=lambda s:-U[s].area):
    if s.endswith('-0'):continue
    near=[t for t in shade if t[0]==s[0] and U[t].distance(U[s])<30];use=[shade[t] for t in near]
    shade[s]=min(range(3),key=lambda c:(use.count(c),c))
  f=[]
  for k in ids:
    rs=[];lost=0
    for p in own[k]:
      for r in [p.exterior]+list(p.interiors):
        q=ring(r)
        if q is None:lost+=1;continue
        rs+=[len(q)]+q
    if lost:raise SystemExit(f'고리를 못 이음 {k} {lost}')
    s,_,w=k.partition('|');g=G[k].difference(sea.buffer(0));g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
    c=shapely.maximum_inscribed_circle(g,tolerance=20);c=c.coords[0] if c.geom_type=='LineString' else c.centroid.coords[0]
    e=dict(k=s,r=enc(rs),l=[round(c[0]),round(c[1])],b=[round(v) for v in g.bounds],a=round(g.area/1e4))
    if w:e['n']=NM.get(w)
    if s in shade:e['h']=shade[s]
    f.append(e)
  a=[]
  for t,q in P:
    a+=[t,len(q)];px=pz=0
    for x,z in q:a+=[x-px,z-pz];px,pz=x,z
  lb={};bb={}
  for s,g in U.items():
    g=g.difference(sea);b=g.bounds;m=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
    c=shapely.maximum_inscribed_circle(m,tolerance=15);c=c.coords[0] if c.geom_type=='LineString' else c.centroid.coords[0];lb[s]=[round(c[0]),round(c[1])];bb[s]=[round(v) for v in b]
  return dict(a=enc(a),f=f),lb,bb,U
def add(o):
  at,lb,bb,U=geo();pos=json.load(open(D+'pos.json'));zs=[];pages=[];no=[]
  import zone as ZN
  for z in atlas_d.Z:
    S=[];sk=[]
    for s in z['s']:
      k=s['k'];v=[]
      for c,kd,n,ja,d,st,q in s['v']:
        w=pos.get(f'{k}|{n}')
        if not w:no.append((k,n));continue
        w=[round(a) for a in w[0]];v.append(dict(c=c,s=3,k=kd,n=n,d=d,j=ja,w=w,st=st))
        if U[k].distance(Point(w))>700:print('구역에서 먼 자리',k,n,round(U[k].distance(Point(w))))
      e=dict(n=s['n'],t=s['t'],v=v,u=k,l=s.get('l') or s['n'],st=s['st'],b=bb[k],lb=lb[k])
      if s.get('e'):e['e']=s['e']
      if k in DETAIL:e['go']=list(DETAIL[k])
      if s.get('m'):e['m']=' · '.join(MK[m] for m in s['m'].split())
      S.append(e);sk.append(k)
    X=[x for x in atlas_d.X if x[0]==z['k']]
    k0=z['k']+'-0';rest=[f['n'] for f in at['f'] if f['k']==k0]
    if X:
      v=[]
      for _,c,kd,n,ja,d,st,q in X:
        w=pos.get(f'{k0}|{n}')
        if not w:no.append((k0,n));continue
        v.append(dict(c=c,s=3,k=kd,n=n,d=d,j=ja,w=[round(a) for a in w[0]],st=st))
      S.append(dict(n='그 밖의 동네',t=' · '.join(rest),v=v,u=k0,l='그 밖의 동네',st='',b=[round(f([x['w'][i] for x in v])+g) for f,i,g in((min,0,-500),(min,1,-500),(max,0,500),(max,1,500))],lb=lb[k0],xr=1))
    zs.append(dict(k=z['k'],n=z['n'],sh=z['sh'],t=z['t'],c=z['c'],i=z['i'],l=list(LBL[z['k']]),b=[round(f(bb[k][i] for k in sk)) for f,i in((min,0),(min,1),(max,2),(max,3))],rest=rest))
    pages.append(dict(k='a'+z['k'],n=z['n'],ic='map',h=z['t'],s=S,at=1))
  if no:raise SystemExit(f'자리 없는 명소 {no}')
  at['z']=zs;o['at']=at
  o['zn']=[dict(k='oo',n='오사카 전체',ic='map',h='오사카를 큰 권역 아홉으로 나눴어요. 지도에서 색을 누르거나 아래에서 골라요.',s=[dict(n=z['n'],t=z['t'],v=[],u=z['k'],l=z['sh'],b=z['b']) for z in zs],at=2)]+pages+o['zn']
  print('오사카 전체',len(at['f']),'면',sum(len(q['s']) for q in pages),'구역',sum(len(s['v']) for q in pages for s in q['s']),'명소',len(json.dumps(at,ensure_ascii=False).encode())//1024,'KB 선')
if __name__=='__main__':
  o=dict(zn=[]);add(o);print({k:len(v) for k,v in Counter(f['k'] for f in o['at']['f']).items()} if 0 else [(f['k'],f.get('n'),f.get('h')) for f in o['at']['f']][:90])
