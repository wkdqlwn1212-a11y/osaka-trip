import json,glob,math,gzip,base64,re,sys
import numpy as np
from collections import defaultdict
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union,linemerge,polygonize
sys.path.insert(0,'/home/claude/v42');import kona
from tiles2_util import *
D='/home/claude/osaka-trip/plan/data/';OUT=D+'m2/'
city=np.load('/home/claude/v42/city.npy');tj=json.load(open(D+'terrain.json'));m=np.frombuffer(base64.b64decode(tj['m']),np.uint8).reshape(tj['ny'],tj['nx']);We,So,Ea,No=tj['bbox']
def terr(x,z):
  la=34.67-z/110950;lo=135.5+x/91553;i=min(tj['ny']-1,max(0,int(round((No-la)/(No-So)*(tj['ny']-1)))));j=min(tj['nx']-1,max(0,int(round((lo-We)/(Ea-We)*(tj['nx']-1)))));return m[i,j]
seen=set();RD=defaultdict(list);RL=[];SU=[];WA=[];PK=[];CO=[];ST=[];PL=[];AE=[]
C={'motorway':0,'trunk':1,'motorway_link':0,'trunk_link':1,'primary':1,'secondary':2,'tertiary':3}
for f in sorted(glob.glob('ov/md_*.gz')):
  for e in json.loads(gzip.open(f).read())['elements']:
    k=(e['type'],e['id'])
    if k in seen:continue
    seen.add(k);t=e.get('tags') or {};ty=e['type']
    if ty=='node':
      x,z=XZ(e['lat'],e['lon'])
      if t.get('railway')=='station' and t.get('name'):ST.append((t['name'],x,z,t.get('name:ko') or '',t.get('station') or ''))
      elif t.get('place') and t.get('name'):PL.append((t['name'],x,z,t.get('name:ko') or '',t['place']))
      continue
    p=geo(e) if ty=='way' else []
    if t.get('highway') in C and len(p)>1:RD[C[t['highway']]].append(LineString(p))
    elif t.get('railway') and len(p)>1:(SU if t['railway']=='subway' or t.get('tunnel')=='yes' else RL).append(LineString(p))
    elif t.get('natural')=='coastline' and len(p)>1:CO.append(LineString(p))
    elif t.get('aeroway') and len(p)>1:AE.append((t['aeroway'],p,t.get('name','')))
    elif t.get('natural')=='water' or t.get('waterway')=='riverbank':
      for q in ([Polygon(p)] if ty=='way' and len(p)>3 else rings(e)):WA.append(q.buffer(0))
    elif t.get('leisure')=='park':
      for q in ([Polygon(p)] if ty=='way' and len(p)>3 else rings(e)):PK.append(q.buffer(0))
print({k:len(v) for k,v in RD.items()},'철',len(RL),len(SU),'해안',len(CO),'물',len(WA),'공원',len(PK),'역',len(ST),'지명',len(PL),'공항',len(AE),flush=True)
# 바다: 해안선으로 나눈 조각 중 지형 자료가 바다인 것
x0,z1=XZ(34.40,135.16);x1,z0=XZ(35.06,135.88);BB=box(x0,z0,x1,z1)
ls=[g for l in CO for g in ((l.intersection(BB)).geoms if hasattr(l.intersection(BB),'geoms') else [l.intersection(BB)]) if g.geom_type=='LineString' and g.length>0]
polys=list(polygonize(unary_union(ls+[LineString(BB.exterior.coords)])));SEA=[]
for q in polys:
  if q.area<4000:continue
  import random;random.seed(1);v=[];mx=q.bounds
  for _ in range(400):
    x=random.uniform(mx[0],mx[2]);z=random.uniform(mx[1],mx[3])
    if q.contains(Point(x,z)):v.append(terr(x,z)==0)
    if len(v)>40:break
  if v and sum(v)/len(v)>.6:SEA.append(q)
print('바다 조각',len(polys),len(SEA),[round(q.area/1e6,1) for q in SEA][:12],flush=True)
# 바깥(해안선 자료 밖)은 지형 격자로
def E(polys,q=2,tol=0,mn=0,hole=2e4):
  o=[]
  for g in polys:
    if g.area<mn:continue
    g=g.simplify(tol) if tol else g
    for g in (g.geoms if hasattr(g,'geoms') else [g]):
      if g.is_empty:continue
      enc([(round(x/q),round(z/q)) for x,z in list(g.exterior.coords)[:-1]],o)
      for h in g.interiors:
        if Polygon(h).area>hole:enc([(round(x/q),round(z/q)) for x,z in list(h.coords)[:-1]],o)
  return ''.join(o)
def EL(L,tol,mn,q=2):
  if not L:return ''
  m=linemerge(L);m=list(m.geoms) if hasattr(m,'geoms') else [m];o=[]
  for g in m:
    if g.length<mn:continue
    enc([(round(x/q),round(z/q)) for x,z in g.simplify(tol).coords],o)
  return ''.join(o)
def grid(M,mn,sm):
  X0,Z0,CS=-56763.6,-45489.5,100.0;R=[]
  nz,nx=M.shape
  for i in range(nz):
    j=0
    while j<nx:
      if M[i,j]:
        e=j
        while e<nx and M[i,e]:e+=1
        R.append(box(X0+j*CS,Z0+i*CS,X0+e*CS,Z0+(i+1)*CS));j=e
      else:j+=1
  U=unary_union(R).buffer(sm).buffer(-2*sm).buffer(sm).simplify(sm*.6);return [g for g in (U.geoms if hasattr(U,'geoms') else [U]) if g.area>mn]
nz,nx=city.shape;sea=np.zeros((nz,nx),bool);mt=np.zeros((nz,nx),bool)
for i in range(nz):
  la=34.67-(-45489.5+(i+.5)*100)/110950;yy=min(tj['ny']-1,max(0,int(round((No-la)/(No-So)*(tj['ny']-1)))));lo=135.5+(-56763.6+(np.arange(nx)+.5)*100)/91553;xx=np.clip(np.round((lo-We)/(Ea-We)*(tj['nx']-1)).astype(int),0,tj['nx']-1)
  sea[i]=(m[yy,xx]==0)&(city[i]==0);mt[i]=(m[yy,xx]==1)&(city[i]==0)
S2=[g for q in grid(sea,4e5,70) for g in ((q.difference(BB)).geoms if hasattr(q.difference(BB),'geoms') else [q.difference(BB)]) if g.geom_type=='Polygon' and g.area>1e5]
land=BB.difference(unary_union(SEA)) if SEA else BB
MT=[g for q in grid(mt,1.2e6,90) for g in ((q.difference(unary_union(SEA))).geoms if hasattr(q.difference(unary_union(SEA)),'geoms') else [q.difference(unary_union(SEA))]) if g.geom_type=='Polygon' and g.area>5e5]
WU=unary_union([w for w in WA if w.area>1500]);WU=[g for g in (WU.geoms if hasattr(WU,'geoms') else [WU])]
SN=json.load(open('sn.json'));KO=kona.conv(sorted({s[0] for s in ST if not s[3]}|{s[0] for s in PL if not s[3]}))
st=[]
G={}
for n,x,z,k,sub in ST:
  for g in G.setdefault(n,[]):
    if math.hypot(g[0]/g[2]-x,g[1]/g[2]-z)<450:g[0]+=x;g[1]+=z;g[2]+=1;break
  else:G[n].append([x,z,1,k])
for n,L in G.items():
  for x,z,c,k in L:st.append([(SN.get(n) or k or KO.get(n) or n).replace('역',''),round(x/c),round(z/c),1 if n in SN else 0,n])
pl=[[ (k or KO.get(n) or n),round(x),round(z),{'city':0,'town':1,'village':1,'suburb':1,'quarter':2,'neighbourhood':3}[p],n] for n,x,z,k,p in PL]
tl=json.load(open('tl.json'))
# 활주로·터미널
run=EL([LineString(p) for a,p,_ in AE if a=='runway'],2,50);tax=EL([LineString(p) for a,p,_ in AE if a=='taxiway'],2,50)
TMN={'関西国際空港第1ターミナル':'1터미널','エアロプラザ':'에어로플라자(호텔·식당)','関西国際空港第2ターミナル国際線':'2터미널 국제선','関西国際空港第2ターミナル国内線':'2터미널 국내선'}
TM=[(Polygon(p).buffer(0),n) for a,p,n in AE if a=='terminal' and len(p)>3];tn=[[TMN.get(n) or kona.conv([n])[n],round(g.centroid.x),round(g.centroid.y),n] for g,n in TM if n]
B=dict(tax=tax,tm=E([g for g,n in TM],2,2),tn=tn,sea=E(SEA,2,6)+E(S2,2,40),mt=E(MT,2,20),w=E(WU,2,7,25000),pk=E(PK,2,8,30000),r0=EL(RD[0],5,60),r1=EL(RD[1],5,60),l=EL(RL,4,120),u=EL(SU,5,120),run=run,st=st,pl=[p for p in pl if p[3]<2],tiles=tl['tiles'])
s=json.dumps(B,ensure_ascii=False,separators=(',',':'));open(OUT+'base.json','w').write(s);print('바탕',len(s.encode())//1024,'KB',{k:len(v) for k,v in B.items()},'gz',len(gzip.compress(s.encode()))//1024,flush=True)
# 중간 타일(8km): 동네 큰길·작은 물·공원·동 이름
T=8000;mt_=defaultdict(lambda:defaultdict(list))
for c,nm in((2,'r2'),(3,'r3')):
  for l in RD[c]:
    for k in cells(l.bounds,T):
      for q in clip(l,*k,T,4):
        if q.geom_type=='LineString' and q.length>2:mt_[k][nm].append(q)
for S_,nm,mn in((WU,'w',1500),(PK,'pk',2500)):
  for g in S_:
    if g.area<mn or g.is_empty:continue
    for k in cells(g.bounds,T):
      for q in clip(g,*k,T,4):
        if q.geom_type=='Polygon' and q.area>200:mt_[k][nm].append(q)
for p in pl:
  if p[3]==3:mt_[(math.floor(p[1]/T),math.floor(p[2]/T))]['pl'].append(p)
tot=0
for k,J in mt_.items():
  o={}
  for nm in('r2','r3'):
    if J[nm]:o[nm]=EL(J[nm],2.5,30,1)
  for nm in('w','pk'):
    if J[nm]:o[nm]=E(J[nm],1,2.5)
  s=json.dumps(o,ensure_ascii=False,separators=(',',':'));open(f'{OUT}m{k[0]}_{k[1]}.json','w').write(s);tot+=len(s.encode())
B['mid']=[f'{a}_{b}' for a,b in mt_];s=json.dumps(B,ensure_ascii=False,separators=(',',':'));open(OUT+'base.json','w').write(s)
print('중간',len(mt_),tot//1024,'KB')
