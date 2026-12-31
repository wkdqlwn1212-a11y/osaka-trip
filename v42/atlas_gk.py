# 교토 전체 권역 선: atlas_g.py 와 같은 방법, 면은 adk_u.py 에서 → admk/geo.pkl   (python3 atlas_gk.py)
# 면 하나 = 단위(unit). 소권역 22 + 나머지 동네(구마다) + 시 밖 42개 시 · 정 · 촌
import pickle,json,math,sys
from collections import defaultdict,Counter
from shapely.geometry import LineString,Polygon,Point,box,MultiPolygon
from shapely.ops import unary_union,polygonize,linemerge
from shapely.strtree import STRtree
from shapely.prepared import prep
import shapely
import adk_u
D='/home/claude/v42/admk/'
M=adk_u.M
def build():
  return adk_u.units()
def eo(R):
  """겹친 고리는 번갈아 바다 · 섬 (지도와 똑같이)"""
  g=Polygon()
  for r in sorted(R,key=lambda r:-r.area):g=g.symmetric_difference(r) if g.intersects(r) else g.union(r)
  return g.buffer(0)
def main():
  import shape as SP
  sea=eo([Polygon(p).buffer(0) for p in SP.geo(json.load(open('/home/claude/osaka-trip/plan/data/m2/bk1.json'))['sea'],2) if len(p)>3]);city=M['京都市'].buffer(0)
  U=build();ids=sorted(U);print(len(ids),'면')
  # 1) 모든 경계를 한 번에 겹쳐서 조각으로
  E=unary_union([U[k].boundary for k in ids]+[city.boundary]);E=unary_union(shapely.set_precision(E,1.0))   # 1m 눈금에 맞춰 실금을 없애요
  P=[p for p in polygonize(E)];print(len(P),'조각')
  T=STRtree([U[k] for k in ids]);own=[]
  whole=unary_union([M[m] for m in M]).buffer(0);wp=prep(whole)
  for p in P:
    c=p.representative_point();h=[ids[i] for i in T.query(c) if U[ids[i]].contains(c)]
    own.append(h[0] if h else ('' if wp.contains(c) else None))
  # 2) 임자 없는 조각과 가는 조각은 가장 길게 맞닿은 이웃에게
  for i,p in enumerate(P):
    if own[i] and p.area<2500 and p.buffer(-9).is_empty:own[i]=''
  TP=STRtree(P);n=1
  while n:
    n=0
    for i in sorted((i for i,o in enumerate(own) if o==''),key=lambda i:P[i].area):
      if P[i].area>5e7:continue
      L=Counter()
      for j in TP.query(P[i]):
        if j!=i and own[j]:
          q=P[i].boundary.intersection(P[j].boundary).length
          if q>0:L[own[j]]+=q
      if L:own[i]=L.most_common(1)[0][0];n+=1
  big=[i for i,o in enumerate(own) if o=='']
  # 아주 작은 섬 조각은 둘러싼 이웃에 붙여요
  for _ in range(3):
    H=defaultdict(list)
    for i,o in enumerate(own):
      if o:H[o].append(i)
    ch=0
    for k,I in H.items():
      g=unary_union([P[i] for i in I]);cs=list(g.geoms) if hasattr(g,'geoms') else [g];mx=max(c.area for c in cs)
      for c in cs:
        if c.area<mx and c.area<(9000 if k[0] in'123456' else 60000):
          J=[i for i in I if c.contains(P[i].representative_point())];L=Counter()
          for i in J:
            for j in TP.query(P[i]):
              if own[j] and own[j]!=k:
                q=P[i].boundary.intersection(P[j].boundary).length
                if q>0:L[own[j]]+=q
          if L:
            for i in J:own[i]=L.most_common(1)[0][0]
            ch+=1
    if not ch:break
  F=defaultdict(list)
  for p,o in zip(P,own):
    if o:F[o].append(p)
  F={k:unary_union(v).buffer(0) for k,v in F.items()}
  # 3) 바다 쪽 남은 자리(부두 끝)는 가까운 면을 조금 넓혀서 덮어요. 바다는 지도의 바다 색이 위에 올라와요
  L=unary_union([P[i] for i in big]) if big else Polygon();print('바다 쪽 남은 곳 km2',round(L.area/1e6,1),'그 가운데 땅',round(L.difference(sea).area/1e6,2));L0=L
  for r in(60,60,80,100,140):
    for k in sorted(F,key=lambda k:-F[k].area):
      if L.is_empty or not F[k].intersects(L.buffer(1)):continue
      e=F[k].buffer(r).intersection(L).difference(sea.buffer(-90))
      if e.area>1:F[k]=F[k].union(e).buffer(0);L=L.difference(e)
  # 4) 선: 이웃이 다른 곳만. 갈림점 사이를 한 줄로 잇고, 끝점은 그대로 두고 줄여요
  ids=sorted(F);E=unary_union([F[k].boundary for k in ids]);E=unary_union(shapely.set_precision(E,1.0));T=STRtree([F[k] for k in ids])
  def sides(l):
    cs=list(l.coords);i=max(range(1,len(cs)),key=lambda i:math.dist(cs[i-1],cs[i]));a,b=cs[i-1],cs[i];mx,mz=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dz=b[0]-a[0],b[1]-a[1];q=math.hypot(dx,dz) or 1;r=[]
    for s in(1,-1):
      c=Point(mx-dz/q*s*1.6,mz+dx/q*s*1.6);h=[ids[j] for j in T.query(c) if F[ids[j]].contains(c)];r.append(h[0] if h else '')
    return r
  g=linemerge(E);arcs=[(*sorted(sides(l)),l) for l in (g.geoms if hasattr(g,'geoms') else [g])]
  inC=lambda k:k and k[0] in'123456'
  o=[]
  for a,b,l in arcs:
    CR=('1-','2-','3-1','3-2','5-1');fl=lambda k:k.startswith(CR)
    t=3.5 if fl(a) and fl(b) else 42 if inC(a) and inC(b) else 60;l2=l if l.length<40 else l.simplify(t)
    if l.is_ring and len(l2.coords)<5:l2=l.simplify(1)
    o.append([a,b,l2])
  # 5) 줄인 선으로 다시 면을 만들고 이름을 찾아요
  R=[p for p in polygonize(unary_union([x[2] for x in o]))];G=defaultdict(list);TF=STRtree([F[k] for k in ids]);miss=0
  for p in R:
    h=Counter({ids[j]:F[ids[j]].intersection(p).area for j in TF.query(p)})
    if h and h.most_common(1)[0][1]>.5*p.area:G[h.most_common(1)[0][0]].append(p)
    else:miss+=p.area
  G={k:unary_union(v) for k,v in G.items()};print('이름 못 찾은 면 km2',round(miss/1e6,2),'없어진 면',[k for k in ids if k not in G])
  pickle.dump((G,o,F),open(D+'geo.pkl','wb'));pickle.dump((sea,L0),open(D+'sea.pkl','wb'))
  # 6) 바다 위의 선은 지워요
  sb=sea.buffer(-25).union(L0.buffer(-3));LN=[]
  for a,b,l in o:
    za,zb=a[:1],b[:1];sa,sb_=a.split('|')[0],b.split('|')[0]
    t=3 if za!=zb else 2 if sa!=sb_ else 1
    if not a or not b:t=3
    g=l.difference(sb if a and b else sea.buffer(30).union(L0.buffer(5)));
    if g.is_empty:continue
    g=linemerge(g) if g.geom_type=='MultiLineString' else g
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
      if q.length>25:LN.append((t,a,b,q))
  pickle.dump(LN,open(D+'ln.pkl','wb'))
  print('선',Counter(x[0] for x in LN),'점',sum(len(x[3].coords) for x in LN),'면 점',sum(len(p.exterior.coords) for g in G.values() for p in (g.geoms if hasattr(g,'geoms') else [g])))
if __name__=='__main__':main()
