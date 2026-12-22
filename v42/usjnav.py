# USJ 안: 건물을 피해 광장·길을 따라 걷는 격자 길찾기
import json,math,heapq,numpy as np,gzip,glob
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
import shapely
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
X0,Z0,X1,Z1=-6560,60,-5560,900;C=2.0;NX=int((X1-X0)/C);NZ=int((Z1-Z0)/C)
B=[];W=[];AR=[];seen=set()
for f in ['/home/claude/v42/usj_osm.json.gz']:  # 유니버설 둘레만 추린 OSM 자료
  for e in json.loads(gzip.open(f).read())['elements']:
    if e['type']!='way' or e['id'] in seen:continue
    b=e.get('bounds')
    if not b:continue
    x,z=XZ((b['minlat']+b['maxlat'])/2,(b['minlon']+b['maxlon'])/2)
    if not(X0-200<x<X1+200 and Z0-200<z<Z1+200):continue
    seen.add(e['id']);t=e.get('tags') or {};p=[XZ(q['lat'],q['lon']) for q in e['geometry'] if q]
    hw=t.get('highway')
    if t.get('building') and t['building'] not in('roof','canopy') and len(p)>3:B.append(Polygon(p).buffer(0))
    elif t.get('natural')=='water' and len(p)>3:B.append(Polygon(p).buffer(0))
    elif hw in('footway','pedestrian','path','steps','corridor','living_street'):
      if t.get('area')=='yes' and len(p)>3:AR.append(Polygon(p).buffer(0))
      elif len(p)>1:W.append((LineString(p),t.get('name') or ''))
gx=X0+(np.arange(NX)+.5)*C;gz=Z0+(np.arange(NZ)+.5)*C;GX,GZ=np.meshgrid(gx,gz)
pts=shapely.points(GX.ravel(),GZ.ravel())
ob=unary_union(B);shapely.prepare(ob);OB=shapely.contains(ob,pts).reshape(NZ,NX)
wa=unary_union([w.buffer(4.5) for w,_ in W]+AR);shapely.prepare(wa);OK=shapely.contains(wa,pts).reshape(NZ,NX)
near=shapely.contains(unary_union([w.buffer(11) for w,_ in W]+[a.buffer(4) for a in AR]),pts).reshape(NZ,NX)
COST=np.where(OK,1.0,np.where(near,1.7,4.0));COST[OB]=60
NAMES=[w for w in W if w[1]]
def cell(p):return int((p[1]-Z0)/C),int((p[0]-X0)/C)
def path(a,b):
  s=cell(a);t=cell(b);D={s:0};P={};H=[(0,s)];dn=set()
  while H:
    _,u=heapq.heappop(H)
    if u in dn:continue
    if u==t:break
    dn.add(u);i,j=u
    for di in(-1,0,1):
      for dj in(-1,0,1):
        if not(di or dj):continue
        v=(i+di,j+dj)
        if not(0<=v[0]<NZ and 0<=v[1]<NX):continue
        c=D[u]+math.hypot(di,dj)*C*COST[v]
        if c<D.get(v,1e18):D[v]=c;P[v]=u;heapq.heappush(H,(c+math.hypot(v[0]-t[0],v[1]-t[1])*C,v))
  q=[t]
  while q[-1]!=s:q.append(P[q[-1]])
  q.reverse();xy=[a]+[(X0+(j+.5)*C,Z0+(i+.5)*C) for i,j in q[1:-1]]+[b]
  # 줄 당기기: 비용이 안 늘면 곧게
  def cost(p,q):
    n=max(1,int(math.dist(p,q)/1.5));s=0
    for k in range(n+1):
      i,j=cell((p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n));s+=COST[min(NZ-1,max(0,i)),min(NX-1,max(0,j))]
    return s/(n+1)*math.dist(p,q)
  acc=[0]
  for p,q in zip(xy,xy[1:]):acc.append(acc[-1]+cost(p,q))
  o=[0];i=0
  while i<len(xy)-1:
    k=i+1
    for m in range(min(len(xy)-1,i+90),i+1,-1):
      if cost(xy[i],xy[m])<=(acc[m]-acc[i])*1.03+.5:k=m;break
    o.append(k);i=k
  xy=[xy[k] for k in o];return dict(m='walk',len=round(sum(math.dist(a,b) for a,b in zip(xy,xy[1:]))),p=[[round(x,1),round(z,1)] for x,z in xy])
if __name__=='__main__':
  import legs3
  T=['U_GATE','U_4D','U_HD','U_SAIDO','U_VC','U_FLY','U_NIN','U_MK','U_DK','U_HP','U_GRA','U_JAWS','U_HP','U_GIFT']
  for a,b in zip(T,T[1:]):r=path(legs3.pt(a),legs3.pt(b));print(a,b,r['len'],round(math.dist(legs3.pt(a),legs3.pt(b))),len(r['p']))
