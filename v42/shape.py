# 구역 모양을 실제 길 · 강 · 산 경계로 깎기 → shape.json   (python3 shape.py. zone_d.py · over_d.py 의 자리가 바뀌면 다시)
import json,math,pickle,os
from shapely.geometry import LineString,Polygon,Point,MultiPoint,box
from shapely.ops import unary_union,polygonize
from shapely.strtree import STRtree
from shapely.prepared import prep
M2='/home/claude/osaka-trip/plan/data/m2/';A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';AI={c:i for i,c in enumerate(A64)}
def dc(s):
  o=[];v=sh=0
  for c in s:
    b=AI[c];v|=(b&31)<<sh
    if b&32:sh+=5
    else:o.append((v>>1) if not v&1 else -((v+1)>>1));v=sh=0
  return o
def geo(s,u=1):
  a=dc(s or '');i=0;R=[]
  while i<len(a):
    n=a[i];i+=1;x=z=0;p=[]
    for _ in range(n):x+=a[i];z+=a[i+1];i+=2;p.append((x*u,z*u))
    R.append(p)
  return R
B=json.load(open(M2+'base.json'))
GR=[pickle.load(open(f,'rb')) for f in('g_ky_.pkl','g_os_.pkl')]
MAIN={'motorway','trunk','primary','secondary','tertiary','trunk_link','primary_link','secondary_link'}
def poly(P):
  o=[]
  for p in P:
    if len(p)>3:
      q=Polygon(p).buffer(0)
      if q.area>0:o.append(q)
  return o
def mid(bb):
  o=[]
  for a in range(math.floor(bb[0]/8000),math.floor(bb[2]/8000)+1):
    for b in range(math.floor(bb[1]/8000),math.floor(bb[3]/8000)+1):
      f=f'{M2}m{a}_{b}.json'
      if os.path.exists(f):o.append(json.load(open(f)))
  return o
WB=poly(geo(B['w'],2));MT=unary_union(poly(geo(B['mt'],2)));SEA=unary_union(poly(geo(B['sea'],2)))
def lines(bb,fine):
  X=box(*bb);L=[]
  for N,A,W,sig,C in GR:
    seen=set()
    for G in (A,C):
      for n,es in G.items():
        p=N.get(n)
        if p is None or not(bb[0]<p[0]<bb[2] and bb[1]<p[1]<bb[3]):continue
        for m,l,w in es:
          if m not in N or (m,n) in seen:continue
          h=W[w][0]
          if fine and h in('steps','corridor','footway','path') and not W[w][1] or not fine and h not in MAIN or W[w][4]:continue
          seen.add((n,m));L.append(LineString([p,N[m]]))
  if not fine:
    for j in mid(bb):
      for k in('r2','r3'):L+=[LineString(p) for p in geo(j.get(k)) if len(p)>1]
    L+=[LineString(p) for p in geo(B['r1'],2) if len(p)>1]
  WA=[w for w in WB if w.intersects(X) and w.area>6000]
  for j in mid(bb):WA+=[w for w in poly(geo(j.get('w'))) if w.intersects(X) and w.area>3000]
  WA=unary_union(WA) if WA else Polygon()
  L=[l for l in L if l.intersects(X)]
  return L,WA
def big(g,mn):
  G=[q for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>mn]
  return sorted(G,key=lambda q:-q.area)
def tidy(g,r,t,mn,keep=3):
  g=g.buffer(r,join_style=2).buffer(-2*r,join_style=2).buffer(r,join_style=2).simplify(t)
  o=[]
  for q in big(g,mn)[:keep]:
    q=Polygon(q.exterior);o.append([round(c) for p in list(q.exterior.coords)[:-1] for c in p])
  return o
def over(q):
  """도시 하나: 길 덩어리마다 가장 가까운 구역에 넣고 합쳐요"""
  Z=[(i,s) for i,s in enumerate(q['s'])];out={}
  near=[(i,s) for i,s in Z if len(s)<=6 or not s[6]];far=[(i,s) for i,s in Z if (i,s) not in near]
  def run(ZZ,lim,fine=0):
    P={i:[Point(*XZ(v[4],v[5])) for v in s[5]] for i,s in ZZ}
    xs=[p.x for V in P.values() for p in V];zs=[p.y for V in P.values() for p in V];bb=(min(xs)-1500,min(zs)-1500,max(xs)+1500,max(zs)+1500)
    L,WA=lines(bb,fine);tk=unary_union(list(out.values())) if out else None;Bk=list(polygonize(unary_union(L+[box(*bb).exterior]+([WA.boundary] if not WA.is_empty else []))))
    H={}
    for i,V in P.items():
      l=LIM.get((q['k'],i),lim);H[i]=(V,l,MultiPoint(V).convex_hull.buffer(l*.55).union(unary_union([p.buffer(l) for p in V])))
    G={i:[] for i in H}
    for b in Bk:
      c=b.representative_point();wet=not WA.is_empty and WA.contains(c) and b.area<9e5
      if wet:continue
      if tk is not None and b.intersection(tk).area>.5*b.area:continue
      D=sorted((min(b.distance(p) for p in V)*.6+min(c.distance(p) for p in V)*.4,i) for i,(V,l,h) in H.items())
      for d,i in D[:2]:
        h=H[i][2]
        if b.intersection(h).area>(.5 if fine else .36)*b.area:G[i].append(b);break
        if any(b.contains(p) for p in H[i][0]):G[i].append(b.intersection(h));break
    for i,g in G.items():
      if not g:print('빈 구역',q['k'],i,q['s'][i][0]);continue
      u=unary_union(g).buffer(14).buffer(-14).difference(SEA)
      if tk is not None:u=u.difference(tk)
      m=unary_union([p.buffer(330) for p in H[i][0]]);u=u.difference(MT.difference(m))
      if (q['k'],i) in RIV:# 강은 물 모양 그대로
        a=box(*RIV[(q['k'],i)]);u=u.union(WA.intersection(a))
      out[i]=u
  FINE=dict(ok=(0,1,2,3,4),oo=(0,1,2,3));LIM={('ok',0):260,('ok',1):380,('ok',2):330,('ok',3):430,('ok',4):420,('oo',0):420,('oo',1):380,('oo',2):380,('oo',3):380,('oo',6):600,('oo',5):700,('oo',8):750}
  RIV={('ok',0):(24300,-37900,25100,-36000)}
  F=FINE[q['k']];run([z for z in near if z[0] in F],420,1);run([z for z in near if z[0] not in F],820)
  for z in far:run([z],900)
  done=[]
  for i in sorted(out,key=lambda i:0 if (q['k'],i) in RIV else 1):
    g=out[i]
    for d in done:g=g.difference(d)
    done.append(g);out[i]=g
  return {i:tidy(g,10,9,9000) for i,g in out.items()}
def zones(q,R):
  """작은 구역: 네모 안의 길 덩어리들"""
  Q=[(i,[Polygon(p) for p in s['p']]) for i,s in enumerate(q['s']) if s.get('p')]
  if not Q:return {}
  A=unary_union([p for _,V in Q for p in V]);bb=A.bounds;bb=(bb[0]-150,bb[1]-150,bb[2]+150,bb[3]+150)
  if (bb[2]-bb[0])*(bb[3]-bb[1])>4e7:return {}
  L,WA=lines(bb,1);Bk=list(polygonize(unary_union(L+([WA.boundary] if not WA.is_empty else []))));o={}
  U={i:unary_union(V) for i,V in Q};G={i:[] for i in U};order={i:n for n,(i,_) in enumerate(Q)}
  for b in Bk:
    D=sorted(((-b.intersection(u).area/b.area,order[i],i) for i,u in U.items() if u.intersects(b)))
    if D and D[0][0]<-.5:G[D[0][2]].append(b)
  for i,g in G.items():
    u=unary_union(g).buffer(9).buffer(-9) if g else Polygon();c=u.area/U[i].area
    if c<.45:# 길 자료가 성기면(놀이공원 · 성 · 절 안) 네모와 섞어요
      u=u.union(U[i])
    k=tidy(u,4,3,500)
    if k:o[i]=k
  return o
PAR=None
def par():
  """작은 구역들이 빈틈없이 채울 큰 틀: 권역 지도의 구역 모양"""
  global PAR
  if PAR:return PAR
  G,_,_=pickle.load(open('adm/geo.pkl','rb'));_,_,C=pickle.load(open('adm/adm.pkl','rb'))
  U=lambda *k:unary_union([g for a,g in G.items() if a.split('|')[0] in k]).buffer(0)
  T=lambda w,f:unary_union([g.buffer(0) for a,n,t,g in C if a==w and n and f(n)])
  kc=T('中央区',lambda n:n=='大阪城');ho=T('浪速区',lambda n:n[:2] in('大国','戎本') or n in('浪速東三丁目','浪速東二丁目','浪速西四丁目','敷津東三丁目','敷津東二丁目')).union(T('西成区',lambda n:n[:3] in('花園北','出城一','出城二','長橋一','中開一','南開一')))
  PAR=dict(dot=U('3-3'),sns=U('3-1','3-2'),nmb=U('3-4','3-5'),cas=kc,usj=U('5-1'),ten=U('4-2').union(ho).buffer(4).buffer(-4))
  return PAR
def tile(q,seed,force=()):
  """길 덩어리마다 가장 많이 겹치거나 가장 가까운 작은 구역에 넣어요. 틀 안에 빈 곳을 남기지 않아요"""
  import shapely
  A=par()[q['k']];bb=A.bounds;bb=(bb[0]-60,bb[1]-60,bb[2]+60,bb[3]+60);L,WA=lines(bb,1)
  X=A.buffer(1);cut=[l.intersection(X) for l in L if l.intersects(X)]+[A.boundary]+([WA.boundary.intersection(X)] if not WA.is_empty else [])
  cut+=[Polygon(p).exterior.intersection(X) for i in force for p in q['s'][i]['p']]   # 길 덩어리보다 좁은 구역(상점가)은 네모 선으로 잘라요
  E=unary_union(shapely.set_precision(unary_union(cut),.5));P=[p for p in polygonize(E) if A.contains(p.representative_point())]
  R={i:unary_union([Polygon(p) for p in s['p']]) for i,s in enumerate(q['s']) if s.get('p')};own=[]
  for p in P:
    c=p.representative_point();b=None
    for i,r in R.items():
      if r.intersects(p):
        v=r.intersection(p).area/p.area
        if v>.34 and (b is None or v>b[0]):b=(v,i)
    if b:own.append(b[1]);continue
    d=[]
    for i,s in enumerate(q['s']):
      m=min([r.distance(c) for r in ([R[i]] if i in R else [])]+[math.hypot(c.x-x,c.y-z)*(1 if i not in R else 1.6) for x,z in seed.get(i,[])] or [1e9]);d.append((m,i))
    own.append(min(d)[1])
  if not force:
    lo=[i for i,g in R.items() if sum(P[k].intersection(g).area for k,o in enumerate(own) if o==i)<.45*g.intersection(A).area]
    if lo:return tile(q,seed,tuple(lo))
  T=STRtree(P)
  for _ in range(6):# 떨어진 작은 조각은 이웃에 붙여요
    ch=0
    for i in set(own):
      I=[k for k,o in enumerate(own) if o==i];g=unary_union([P[k] for k in I]).buffer(.01);cs=list(g.geoms) if hasattr(g,'geoms') else [g];mx=max(c.area for c in cs)
      for c in cs:
        if c.area<mx and c.area<max(4000,.2*mx):
          J=[k for k in I if c.contains(P[k].representative_point())];N={}
          for k in J:
            for j in T.query(P[k]):
              if own[j]!=i:
                l=P[k].boundary.intersection(P[j].boundary).length
                if l>0:N[own[j]]=N.get(own[j],0)+l
          if N:
            b=max(N,key=N.get)
            for k in J:own[k]=b
            ch+=1
    if not ch:break
  ks=sorted(set(own));F=[unary_union([P[k] for k,o in enumerate(own) if o==i]).buffer(0) for i in ks]
  F=[shapely.set_precision(f,.5) for f in F];S=shapely.coverage_simplify(F,3.2);o={}
  for i,g in zip(ks,S):
    v=[]
    for p in sorted((g.geoms if hasattr(g,'geoms') else [g]),key=lambda p:-p.area):
      if p.area>60:v.append([round(c) for a in list(p.exterior.coords)[:-1] for c in a])
    o[i]=v
  miss=[(i,s['n']) for i,s in enumerate(q['s']) if i not in o]
  if miss:print('빈 구역',q['k'],miss)
  return o
if __name__=='__main__':
  import over_d,zone_d;from over_d import XZ
  GD=json.load(open('/home/claude/osaka-trip/plan/data/guide.json'));SD={}
  PL={p['k']:p for p in GD['pl']}
  for z in GD['zn']:# 네모가 없는 구역은 그 안의 장소 자리로
    for i,s in enumerate(z['s']):
      w=[]
      for x in s['v']:
        r=x.get('r');a=x.get('w')
        if not a and r and r[0]=='p':
          g,k=map(int,r[3].split('-'));a=(PL[r[1]]['T'][r[2]][g]['i'][k]).get('w')
        if a:w.append(a[:2])
      SD.setdefault(z['k'],{})[i]=w
  o={q['k']:over(q) for q in over_d.O}
  for q in zone_d.Z:o[q['k']]=tile(q,SD.get(q['k'],{})) if q['k'] in par() else zones(q,0)
  json.dump(o,open('shape.json','w'),separators=(',',':'));print({k:(len(v),sum(len(p)//2 for V in v.values() for p in V)) for k,v in o.items()},os.path.getsize('shape.json')//1024,'KB')
