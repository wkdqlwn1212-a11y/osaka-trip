# 바탕 지도를 교토부 끝까지 넓혀요 → data/m2/bk1.json (교토 전체 지도를 열 때만 받음) + 북쪽 · 동쪽 8km 타일(m*.json)
import json,glob,math,gzip,re,sys,os
import numpy as np
from collections import defaultdict
from shapely.geometry import LineString,Polygon,box,Point,MultiPolygon
from shapely.ops import unary_union,linemerge,polygonize
from shapely.prepared import prep
from tiles2_util import *
import kona,kdem,hole,shape as SP
OUT='/home/claude/osaka-trip/plan/data/m2/'
EX=[-56764,-45490,44022,38910]
N=[round(XZ(0,134.80)[0]),round(XZ(35.84,0)[1]),round(XZ(0,136.14)[0]),-45450]
E_=[43980,-45490,N[2],round(XZ(34.60,0)[1])]
NB=unary_union([box(*N),box(*E_)]);a,b=XZ(34.40,135.16);c,d=XZ(35.06,135.88);OLD=box(a,d,c,b);NEW=unary_union([NB,box(EX[0],-45490,EX[2],d+1),box(c-1,-45490,EX[2],E_[3])]).difference(OLD)
C={'motorway':0,'trunk':1,'motorway_link':0,'trunk_link':1,'primary':1,'secondary':2,'tertiary':3}
BIG=set('亀岡 園部 日吉 福知山 綾部 天橋立 宮津 西舞鶴 東舞鶴 鞍馬 貴船口 八瀬比叡山口 笠置 京丹後大宮 峰山 網野 久美浜 夕日ヶ浦木津温泉 大江 与謝野 和知 胡麻 松尾寺 加茂 国際会館'.split())
def load(pat,seen,keep=None):
  R=dict(RD=defaultdict(list),RL=[],SU=[],WA=[],PK=[],CO=[],ST=[],PL=[])
  for f in sorted(g for p in pat for g in glob.glob('ov/'+p)):
    for e in json.loads(gzip.open(f).read())['elements']:
      t=e.get('tags') or {};ty=e['type'];k=(ty,e['id'],'h' if t.get('highway') else '')
      if k in seen:continue
      seen.add(k)
      if ty=='node':
        x,z=XZ(e['lat'],e['lon'])
        if t.get('railway')=='station' and t.get('name'):R['ST'].append((t['name'],x,z,t.get('name:ko') or '',t.get('station') or ''))
        elif t.get('place') and t.get('name'):R['PL'].append((t['name'],x,z,t.get('name:ko') or '',t['place']))
        continue
      p=geo(e) if ty=='way' else []
      if t.get('highway') in C and len(p)>1:R['RD'][C[t['highway']]].append(LineString(p))
      elif t.get('railway') and len(p)>1:(R['SU'] if t['railway']=='subway' or t.get('tunnel')=='yes' else R['RL']).append(LineString(p))
      elif t.get('natural')=='coastline' and len(p)>1:R['CO'].append(LineString(p))
      elif t.get('natural')=='water' or t.get('waterway')=='riverbank':
        for q in ([Polygon(p)] if ty=='way' and len(p)>3 else rings(e)):R['WA'].append(q.buffer(0))
      elif t.get('leisure')=='park':
        for q in ([Polygon(p)] if ty=='way' and len(p)>3 else rings(e)):R['PK'].append(q.buffer(0))
  return R
parts=lambda g:[] if g.is_empty else [q for q in (g.geoms if hasattr(g,'geoms') else [g])]
def E(polys,q=2,tol=0,mn=0,hole=2e4):
  o=[]
  for g in polys:
    if g.area<mn:continue
    g=g.simplify(tol) if tol else g
    for g in parts(g):
      if g.geom_type!='Polygon':continue
      enc([(round(x/q),round(z/q)) for x,z in list(g.exterior.coords)[:-1]],o)
      for h in g.interiors:
        if Polygon(h).area>hole:enc([(round(x/q),round(z/q)) for x,z in list(h.coords)[:-1]],o)
  return ''.join(o)
def EL(L,tol,mn,q=2):
  if not L:return ''
  m=unary_union(L) if len(L)>1 else L[0];m=linemerge(m) if m.geom_type=='MultiLineString' else m;o=[]
  for g in parts(m):
    if g.geom_type!='LineString' or g.length<mn:continue
    enc([(round(x/q),round(z/q)) for x,z in g.simplify(tol).coords],o)
  return ''.join(o)
def mount(R):
  """산: 100m 격자에서 가파르거나 높은 곳을 둥글게 이어요"""
  import contourpy
  from scipy.ndimage import gaussian_filter
  x0,z0,x1,z1=R;H=kdem.grid(x0-1500,z0-1500,x1+1500,z1+1500);M=((kdem.relief(H,3)>25)&(H>100))|((kdem.relief(H,2)>48)&(H>8));F=gaussian_filter(M.astype(float),1.6)
  xs=x0-1500+(np.arange(H.shape[1])+.5)*100;zs=z0-1500+(np.arange(H.shape[0])+.5)*100
  P,O=contourpy.contour_generator(xs,zs,F,fill_type='OuterOffset').filled(.5,9);o=[]
  for p,q in zip(P,O):
    r=[p[q[i]:q[i+1]] for i in range(len(q)-1)];g=Polygon(r[0],[h for h in r[1:] if len(h)>3 and abs(Polygon(h).area)>2.5e5]).buffer(0)
    for g in parts(g):
      if g.area>5e5:o.append(g)
  return unary_union(o).intersection(box(*R)),H
if __name__=='__main__':
  F=load(['kf_*.gz','ke_*.gz'],set());print({k:(len(v) if k!='RD' else {a:len(b) for a,b in v.items()}) for k,v in F.items()},flush=True)
  A=kdem.mosaic()
  def h(x,z):return float(kdem.sample(A,np.array([34.67-z/110950]),np.array([135.5+x/91553]))[0])
  # 바다: 해안선으로 자른 조각 가운데 높이가 0 아래인 것
  p0,p1=XZ(35.805,134.845),XZ(0,136.095);B=box(p0[0],p0[1],p1[0],N[3]);ls=[g for l in F['CO'] for g in parts(l.intersection(B)) if g.geom_type=='LineString'];SEA=[]
  import random;random.seed(2)
  for q in polygonize(unary_union(ls+[LineString(B.exterior.coords)])):
    if q.area<6000:continue
    v=[];b=q.bounds
    for _ in range(900):
      x,z=random.uniform(b[0],b[2]),random.uniform(b[1],b[3])
      if q.contains(Point(x,z)):v.append(h(x,z)<1.2)
      if len(v)>60:break
    if v and sum(v)/len(v)>.6:SEA.append(q)
  # 자료 가장자리 바깥 띠는 높이 격자로
  import contourpy;x0,z0,x1,z1=N;H=kdem.grid(x0-300,z0-300,x1+300,z1);xs=x0-300+(np.arange(H.shape[1])+.5)*100;zs=z0-300+(np.arange(H.shape[0])+.5)*100
  P,O=contourpy.contour_generator(xs,zs,(H<.5).astype(float),fill_type='OuterOffset').filled(.5,9)
  for p,q in zip(P,O):
    r=[p[q[i]:q[i+1]] for i in range(len(q)-1)];g=Polygon(r[0],[u for u in r[1:] if len(u)>3]).buffer(0).difference(B.buffer(-60)).intersection(box(*N))
    SEA+=[u for u in parts(g) if u.geom_type=='Polygon' and u.area>3e5]
  S=unary_union([g.simplify(7).buffer(2) for g in SEA]).simplify(5).buffer(0);print('바다',len(SEA),round(S.area/1e6),'km2',flush=True)
  MT=[]
  for R in(N,E_):
    m,_=mount(R);MT+=[g for g in parts(m.difference(S.buffer(30))) if g.geom_type=='Polygon' and g.area>4e5]
  print('산',len(MT),round(sum(g.area for g in MT)/NB.area,2),flush=True)
  bw=[Polygon(p).buffer(0) for p in SP.geo(SP.B['w'],2) if len(p)>3];big=max(bw,key=lambda g:g.area)
  WU=unary_union([w for w in F['WA'] if w.area>9000]);WU=[g for g in parts(WU.difference(big.buffer(60)).difference(OLD)) if g.geom_type=='Polygon' and g.area>22000 and g.intersects(NEW)]
  print('물',len(WU),round(sum(g.area for g in WU)/1e6),'km2')
  cut=lambda L:[g for l in L if l.intersects(NEW) for g in parts(l.intersection(NEW)) if g.geom_type=='LineString']
  r0,r1,rl=cut(F['RD'][0]),cut(F['RD'][1]),cut(F['RL'])
  old=[(s[1],s[2],s[4]) for s in SP.B['st']];G={}
  need=sorted({s[0] for s in F['ST'] if not s[3]}|{p[0] for p in F['PL'] if not p[3]});KO=kona.conv(need)
  for n,x,z,k,_ in F['ST']:
    if not NB.contains(Point(x,z)) or any(o[2]==n and math.hypot(o[0]-x,o[1]-z)<600 for o in old):continue
    for g in G.setdefault(n,[]):
      if math.hypot(g[0]/g[2]-x,g[1]/g[2]-z)<450:g[0]+=x;g[1]+=z;g[2]+=1;break
    else:G[n].append([x,z,1,k])
  st=[[re.sub(r'역$','',k or KO.get(n) or n),round(x/c),round(z/c),1 if n in BIG else 0,n] for n,L in G.items() for x,z,c,k in L]
  op={p[4] for p in SP.B['pl']};pl=[[(k or KO.get(n) or n),round(x),round(z),{'city':0,'town':1,'village':1,'suburb':1}.get(p,2),n] for n,x,z,k,p in F['PL'] if NB.contains(Point(x,z)) and n not in op]
  J=dict(xs=[N,E_],sea=E([g for g in parts(S) if g.geom_type=='Polygon'],2,14,2e4),mt=E(MT,2,34,0,2.5e5),w=hole.fix(E(WU,2,10,0))[0],r0=EL(r0,9,80),r1=EL(r1,11,120),l=EL(rl,8,160),st=st,pl=[p for p in pl if p[3]<2])
  # 8km 타일: 교토부 둘레만. 옛 자료와 새 자료가 만나는 칸은 둘 다 넣고 다시 만들어요
  import pickle
  adm=json.loads(gzip.open('ov/kb_adm.json.gz').read())['elements'];KY=unary_union([q.buffer(0) for e in adm if e['tags']['admin_level']=='7' for q in rings(e)]).simplify(60).buffer(3500);kp=prep(KY)
  T=8000;R=load(['md_*.gz','kn_*.gz','kg_*.gz','ke_*.gz'],set());oldm=set(SP.B['mid']);want=set()
  for k in cells(NB.bounds,T):
    q=box(k[0]*T,k[1]*T,k[0]*T+T,k[1]*T+T)
    if q.intersects(NEW) and kp.intersects(q.intersection(NEW)):want.add(k)
  W_=unary_union([w for w in R['WA'] if w.area>1500 and w.area<4e8]);W_=parts(W_);mt=defaultdict(lambda:defaultdict(list))
  for c,nm in((2,'r2'),(3,'r3')):
    for l in R['RD'][c]:
      for k in cells(l.bounds,T):
        if k in want:
          for q in clip(l,*k,T,4):
            if q.geom_type=='LineString' and q.length>2:mt[k][nm].append(q)
  for S_,nm,mn in((W_,'w',1500),(R['PK'],'pk',2500)):
    for g in S_:
      if g.area<mn or g.is_empty:continue
      for k in cells(g.bounds,T):
        if k in want:
          for q in clip(g,*k,T,4):
            if q.geom_type=='Polygon' and q.area>200:mt[k][nm].append(q)
  tot=0;mid=[];RE=[]
  for k,j in mt.items():
    o={}
    for nm in('r2','r3'):
      if j[nm]:o[nm]=EL(j[nm],4,40,1)
    for nm in('w','pk'):
      if j[nm]:o[nm]=E(j[nm],1,3.5)
    s=json.dumps(o,ensure_ascii=False,separators=(',',':'));n=f'{k[0]}_{k[1]}';re_=n in oldm;open(f"{OUT}m{n}{'n' if re_ else ''}.json",'w').write(s);tot+=len(s);(RE if re_ else mid).append(n)
  J['mid']=mid;J['re']=RE;s=json.dumps(J,ensure_ascii=False,separators=(',',':'));open(OUT+'bk1.json','w').write(s)
  print('넓힌 바탕',len(s.encode())//1024,'KB',{k:len(v) for k,v in J.items()},'gz',len(gzip.compress(s.encode()))//1024,'· 타일',len(mt),'새로',len(mid),tot//1024,'KB',flush=True)
