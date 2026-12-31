# 들어갈 건물 모양 → plan/data/hl.json   (OSM 건물에서 그 자리의 건물을 찾아요)
import json,gzip,glob,math,re,pickle,os
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,polygonize
from shapely.strtree import STRtree
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
D='/home/claude/osaka-trip/plan/data/'
G=json.load(open(D+'guide.json'));PL=json.load(open('/home/claude/v42/plans43.json'))['N'];S=json.load(open(D+'routes.json'))['S']
C='/tmp/hl_b.pkl'
if os.path.exists(C):B=pickle.load(open(C,'rb'))
else:
  B=[];seen=set()
  for f in sorted(glob.glob('ov/os_*.gz')+glob.glob('ov/ky_*.gz')):
    for e in json.loads(gzip.open(f).read())['elements']:
      i=(e['type'],e['id'])
      if i in seen:continue
      seen.add(i);t=e.get('tags') or {}
      if t.get('building','no')=='no':continue
      if e['type']=='way':
        p=[XZ(q['lat'],q['lon']) for q in e.get('geometry') or [] if q];Q=[Polygon(p)] if len(p)>3 else []
      elif e['type']=='relation':
        L=[LineString([XZ(q['lat'],q['lon']) for q in m['geometry'] if q]) for m in e.get('members',[]) if m.get('type')=='way' and m.get('role') in('outer','') and m.get('geometry') and len(m['geometry'])>1]
        Q=list(polygonize(unary_union(L))) if len(L)>1 else [Polygon(L[0].coords)] if L and len(L[0].coords)>3 else []
      else:continue
      for q in Q:
        q=q if q.is_valid else q.buffer(0)
        for s in(q.geoms if hasattr(q,'geoms') else [q]):
          if s.area>6:B.append((s,t.get('name') or ''))
  pickle.dump(B,open(C,'wb'))
T=STRtree([b[0] for b in B]);print('건물',len(B))
def find(x,z,r=9):
  p=Point(x,z);b=None
  for i in T.query(p.buffer(r)):
    s,n=B[i];d=s.distance(p)
    if d<=r:
      k=(d>0.01,d,s.area)
      if b is None or k<b[0]:b=(k,s,n)
  return b and (b[1],b[2],b[0][1])
SK={'U_HD','U_HP','U_DK','U_GRA','U_DINO','U_VIL','U_FROG','DAI','DONKI_M','KYB','SNS_ST','TN4','HOTEL','IMA','OKJ','UCI','NKJ','SNS','OSAKA_JR','KYO_JR','GSJ','YDB','NMB','KIX','KIXT','UKBT','UKB_BUS','GOJO_TX','NK_SIM_TX','DOT_TX','ORANGE','SANKAKU','ARCADE','DOT','HANAMI','ISHIBE','NINEN','KUMONOCHA','KODAI','CHION','TATSUMI','EBISU_K','YASUI','KIYO','GOZA','CRUISE','HOZENJI','YSK','U_GATE','U_NIN'}
O={};A=[];ix={}
def put(x,z,r=9):
  f=find(x,z,r)
  if not f:return None
  s,n,d=f;k=(round(s.centroid.x,1),round(s.centroid.y,1))
  if k not in ix:
    c=[(round(a,1),round(b,1)) for a,b in s.simplify(.35).exterior.coords[:-1]];ix[k]=len(A);A.append([v for p in c for v in p])
  return ix[k],n,round(d,1),round(s.area)
at={}
for q in PL.values():
  for k,w in q['places'].items():at.setdefault(k,w)
use={s['at'] for q in PL.values() for d in q['days'] for s in d if s.get('at')}|{'IMAIYA','AJINOYA','IMAI','SANGOKU'}
at.update({k:json.load(open('pl3.json')).get(k) for k in('IMAIYA','AJINOYA','IMAI','SANGOKU') if k not in at})
o=dict(p=A,at={},inn={})
for k in sorted(use-SK):
  w=at.get(k) or S.get(k)
  if not w:print('자리 없음',k);continue
  if abs(w[0]+6100)<700 and 0<w[1]<900:r=put(w[0],w[1],14)
  else:r=put(w[0],w[1])
  if r:o['at'][k]=r[0]
  print('단계',k,w[:2],r and r[1:])
for q in G['in']:
  if q.get('fl') and q['k']!='in-tenshu':
    v=q['v'][0];r=put(v['x'],v['z']);
    if r:o['inn'][q['k']]={'*':r[0]}
    print('안',q['k'],r and r[1:]);continue
  if q.get('fl'):
    v=q['v'][0];r=put(v['x'],v['z']);o['inn'][q['k']]={'*':r[0]};continue
  m={}
  for i,v in enumerate(q['v']):
    if v['t'] in('go',) or re.search('공원|다리|계단|골목|돌길|거리|요코초|폭포|배$|크루즈|정원|불상|간판|가게들|조온테이|미용수|메오토|할리우드|호그와트|금지된|성 걷기|해리포터|동키콩|그래머시|도구야',v['n']):continue
    r=put(v['x'],v['z'],7 if q['z']!='usj' else 12)
    if r:m[i]=r[0]
    print('안',q['k'],i,v['n'],v['r'],r and r[1:])
  if m:o['inn'][q['k']]=m
json.dump(o,open(D+'hl.json','w'),separators=(',',':'));print(len(A),'채',os.path.getsize(D+'hl.json')//1024,'KB')
