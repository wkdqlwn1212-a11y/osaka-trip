import math
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union,polygonize
T=1000
A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def vi(o,v):
  v=(v<<1) if v>=0 else ((-v)<<1)-1
  while v>=32:o.append(A64[(v&31)|32]);v>>=5
  o.append(A64[v])
def enc(pts,o):
  vi(o,len(pts));px=pz=0
  for x,z in pts:vi(o,x-px);vi(o,z-pz);px,pz=x,z
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
def geo(e):
  g=e.get('geometry')
  return [XZ(p['lat'],p['lon']) for p in g if p] if g else []
def rings(e):
  # 관계(여러 조각) 바깥 고리 만들기
  L=[]
  for m in e.get('members',[]):
    if m.get('type')=='way' and m.get('role') in('outer','') and m.get('geometry'):
      p=[XZ(q['lat'],q['lon']) for q in m['geometry'] if q]
      if len(p)>1:L.append(LineString(p))
  if not L:return []
  return [p for p in polygonize(unary_union(L))] if len(L)>1 else [Polygon(L[0].coords)] if len(L[0].coords)>3 else []
def key(x,z):return (math.floor(x/T),math.floor(z/T))
def cells(b,T=T):
  for kx in range(math.floor(b[0]/T),math.floor(b[2]/T)+1):
    for kz in range(math.floor(b[1]/T),math.floor(b[3]/T)+1):yield kx,kz
def clip(g,kx,kz,T=T,m=2):
  q=g.intersection(box(kx*T-m,kz*T-m,kx*T+T+m,kz*T+T+m))
  return q.geoms if hasattr(q,'geoms') else [q]
