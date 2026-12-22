# 3D 앱과 같은 건물·길·가게 자료 → 2D 지도 타일(1km) + 바탕 지도
import json,glob,math,re,subprocess,os,gzip,sys
import numpy as np
from collections import defaultdict,Counter
from shapely.geometry import LineString,Polygon,box,shape
from shapely.ops import unary_union,linemerge
import xml.etree.ElementTree as ET
D='/home/claude/osaka-trip/plan/data/';OUT=D+'m2/';os.makedirs(OUT,exist_ok=True)
for f in glob.glob(OUT+'*.json'):os.remove(f)
T=1000
AR=['namba','usj','umeda','castle','hotel','higashiyama','kyotost','inari','kix','ukb','nara']
fs=[D+k+'.json' for k in AR]+sorted(glob.glob(D+'cr/*.json'))
RW=[0,14,13,10,8,5,5,4,6,3.5,2.2,2,2.2,2,8,7,6,8]
# 길 종류 묶음: 0 고속·간선 1 큰길 2 중간길 3 동네길 4 보행길(상점가) 5 이면도로 6 인도·샛길 7 계단
CL={0:0,1:0,2:1,3:1,4:2,5:3,6:3,7:3,8:4,9:5,10:6,11:6,12:7,13:6,14:0,15:1,16:2,17:1}
A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def vi(o,v):
  v=(v<<1)^(v>>63) if v>=0 else ((-v)<<1)-1
  while v>=32:o.append(A64[(v&31)|32]);v>>=5
  o.append(A64[v])
def enc(pts,o):  # 0.5m 단위 정수점, 앞에 개수
  vi(o,len(pts));px=pz=0
  for x,z in pts:vi(o,x-px);vi(o,z-pz);px,pz=x,z
tb=defaultdict(list);tr=defaultdict(lambda:defaultdict(list));tw=defaultdict(list);tg=defaultdict(list);tl=defaultdict(list);tp=defaultdict(list)
seenb=set();seenp=set();big=defaultdict(list);rails=[];water=[];bb=[]
def key(x,z):return (math.floor(x/T),math.floor(z/T))
def clipadd(D,geom,kx,kz,mk):
  q=geom.intersection(box(kx*T-2,kz*T-2,kx*T+T+2,kz*T+T+2))
  for g in (q.geoms if hasattr(q,'geoms') else [q]):mk(g)
def cells(b):
  for kx in range(math.floor(b[0]/T),math.floor(b[2]/T)+1):
    for kz in range(math.floor(b[1]/T),math.floor(b[3]/T)+1):yield kx,kz
for f in fs:
  j=json.load(open(f));cx,cz=j['c'];nm=os.path.basename(f)[:-5];xs=[];zs=[]
  for b in j['b']:
    n=b[1]&4095;P=[(cx+b[2+i*2]/2,cz+b[3+i*2]/2) for i in range(n)]
    if n<3:continue
    k=(round(P[0][0]),round(P[0][1]),round(P[n//2][0]),round(P[n//2][1]))
    if k in seenb:continue
    seenb.add(k);x=sum(p[0] for p in P)/n;z=sum(p[1] for p in P)/n;xs.append(x);zs.append(z)
    tb[key(x,z)].append((b[0],P))
  if nm in AR and xs:bb.append((nm,min(xs),min(zs),max(xs),max(zs)))
  for r in j['r']:
    c=CL.get(r[0],5);n=r[1]
    if n<2:continue
    P=[(cx+r[2+i*2]/2,cz+r[3+i*2]/2) for i in range(n)];L=LineString(P)
    if c<=1 or (c==2):big[c].append(L)
    for kx,kz in cells(L.bounds):
      clipadd(tr,L,kx,kz,lambda g,kx=kx,kz=kz,c=c:tr[(kx,kz)][c].append(list(g.coords)) if g.geom_type=='LineString' and g.length>1 else None)
  for g in j['g']:
    if g[0] not in(1,2):continue
    n=g[1]
    if n<3:continue
    P=Polygon([(cx+g[2+i*2]/2,cz+g[3+i*2]/2) for i in range(n)]).buffer(0)
    if P.is_empty:continue
    if g[0]==1:water.append(P)
    for kx,kz in cells(P.bounds):
      D2=tw if g[0]==1 else tg
      clipadd(D2,P,kx,kz,lambda q,kx=kx,kz=kz,D2=D2:D2[(kx,kz)].append(list(q.simplify(.4).exterior.coords)[:-1]) if q.geom_type=='Polygon' and q.area>12 else None)
  for r in j['rl']:
    n=r[1]
    if n<2:continue
    L=LineString([(cx+r[2+i*2]/2,cz+r[3+i*2]/2) for i in range(n)]);rails.append(L)
    for kx,kz in cells(L.bounds):clipadd(tl,L,kx,kz,lambda q,kx=kx,kz=kz:tl[(kx,kz)].append(list(q.coords)) if q.geom_type=='LineString' and q.length>1 else None)
  for p in j['p']:
    k=(p[3],round(p[0]/6),round(p[1]/6))
    if k in seenp or not p[3]:continue
    seenp.add(k);tp[key(p[0],p[1])].append([p[0],p[1],p[2],p[3],p[4] or '',p[6],p[7] or '',p[10],p[11]])
  for p in j.get('px',[]):
    if p[5]=='o' and p[6] not in('police','information'):continue
    if p[5]=='l' or p[6] in('social_facility','community_centre','information','love_hotel','apartment'):continue
    k=(p[2],round(p[0]/6),round(p[1]/6))
    if k in seenp or not p[2]:continue
    seenp.add(k);c={'e':'e','b':'b','m':'m','h':'h','w':'w','r':'r','g':'g','o':'g'}[p[5]]
    tp[key(p[0],p[1])].append([p[0],p[1],c,p[2],p[3] or '',p[6],'',p[7],p[8]])
# 원본 지도에서만 얻는 것: 화장실·물품보관함·지하철 출구·엘리베이터·역
g_=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950);ST={};seen=set()
for f in glob.glob('/home/claude/osm/raw/*.xml.gz'):
  try:r=ET.parse(gzip.open(f)).getroot()
  except:continue
  N={n.get('id'):g_(float(n.get('lat')),float(n.get('lon'))) for n in r.iter('node')}
  for e in list(r.iter('node'))+list(r.iter('way')):
    t={x.get('k'):x.get('v') for x in e.iter('tag')}
    if not t:continue
    am=t.get('amenity');q=None
    if am=='toilets':q=('T',t.get('name') or '화장실','toilets')
    elif am in('luggage_locker','lockers') or t.get('shop')=='luggage_locker':q=('L',t.get('name') or '물품보관함','locker')
    elif t.get('railway')=='subway_entrance':q=('X',t.get('ref') or t.get('name') or '','exit')
    elif t.get('highway')=='elevator':q=('V','엘리베이터','elevator')
    elif t.get('railway') in('station','halt') and t.get('name'):q=('S',t['name'],t.get('operator') or '')
    elif am=='taxi':q=('C',t.get('name') or '택시 타는 곳','taxi')
    if not q:continue
    P=[N[x.get('ref')] for x in e.iter('nd') if x.get('ref') in N] or [N.get(e.get('id'))]
    if not P[0]:continue
    x=sum(a for a,_ in P)/len(P);z=sum(b for _,b in P)/len(P);k=(q[0],q[1],round(x/8),round(z/8))
    if k in seen:continue
    seen.add(k)
    if q[0]=='S':ST.setdefault(q[1],[]).append((x,z,q[2]));continue
    tp[key(x,z)].append([round(x,1),round(z,1),q[0],q[1],q[1] if q[0]!='X' else q[1],q[2],t.get('opening_hours') or '',None,None])
# 한글 이름
names=sorted({p[3] for v in tp.values() for p in v if not p[4]}|set(ST));json.dump(names,open('/tmp/jn.json','w'),ensure_ascii=False)
subprocess.run(['node','/home/claude/v42/jako.mjs','/tmp/jn.json','/tmp/jo.json'],check=True);KO=dict(zip(names,json.load(open('/tmp/jo.json'))))
n=0;tot=0;sizes=[]
for k in sorted(set(tb)|set(tr)|set(tw)|set(tg)|set(tp)|set(tl)):
  ox,oz=k[0]*T,k[1]*T;I=lambda P:[(round((x-ox)*2),round((z-oz)*2)) for x,z in P]
  def S(L,pre=None):
    o=[]
    for q in L:
      if pre is not None:vi(o,max(0,round(q[0]/20)));q=q[1]
      P=I(q);R=[P[0]]
      for p in P[1:]:
        if p!=R[-1]:R.append(p)
      enc(R,o)
    return ''.join(o)
  J={}
  if tb[k]:J['b']=S(tb[k],1)
  if tr[k]:
    rr={}
    for c,L in tr[k].items():
      m=linemerge([LineString(x) for x in L if len(x)>1]);m=list(m.geoms) if hasattr(m,'geoms') else [m]
      rr[c]=S([list(q.simplify(.35).coords) for q in m if q.length>1])
    J['r']=rr
  if tw[k]:J['w']=S(tw[k])
  if tg[k]:J['g']=S(tg[k])
  if tl[k]:J['l']=S(tl[k])
  if tp[k]:J['p']=[[round(p[0]-ox,1),round(p[1]-oz,1),p[2],(p[4] or KO.get(p[3],'') or p[3])[:28],p[3][:40] if p[3]!=p[4] else '',p[5],p[6][:60],*( [p[7],p[8]] if p[7] is not None else [])] for p in tp[k]]
  s=json.dumps(J,ensure_ascii=False,separators=(',',':'));open(f'{OUT}{k[0]}_{k[1]}.json','w').write(s);n+=1;tot+=len(s.encode());sizes.append((len(s.encode()),k))
print('타일',n,'합',tot//1024,'KB','큰 것',sorted(sizes)[-6:])
# 바탕 지도
city=np.load('/home/claude/v42/city.npy');tj=json.load(open(D+'terrain.json'));import base64
m=np.frombuffer(base64.b64decode(tj['m']),np.uint8).reshape(tj['ny'],tj['nx']);W,So,E,No=tj['bbox']
X0,Z0,CS=-56763.6,-45489.5,100.0
nx,nz=city.shape[1],city.shape[0]
sea=np.zeros((nz,nx),bool);mt=np.zeros((nz,nx),bool)
for i in range(nz):
  la=34.67-(Z0+(i+.5)*CS)/110950;yy=min(tj['ny']-1,max(0,int(round((No-la)/(No-So)*(tj['ny']-1)))))
  lo=135.5+(X0+(np.arange(nx)+.5)*CS)/91553;xx=np.clip(np.round((lo-W)/(E-W)*(tj['nx']-1)).astype(int),0,tj['nx']-1)
  sea[i]=(m[yy,xx]==0)&(city[i]==0);mt[i]=(m[yy,xx]==1)&(city[i]==0)
def poly(M,mn,sm):
  R=[]
  for i in range(nz):
    j=0
    row=M[i]
    while j<nx:
      if row[j]:
        e=j
        while e<nx and row[e]:e+=1
        R.append(box(X0+j*CS,Z0+i*CS,X0+e*CS,Z0+(i+1)*CS));j=e
      else:j+=1
  U=unary_union(R).buffer(sm).buffer(-2*sm).buffer(sm).simplify(sm*.6)
  return [g for g in (U.geoms if hasattr(U,'geoms') else [U]) if g.area>mn]
SEA=poly(sea,4e5,70);MT=poly(mt,1.5e6,90);print('바다',len(SEA),'산',len(MT))
def E(polys):
  o=[]
  for g in polys:
    enc([(round(x/2),round(z/2)) for x,z in list(g.exterior.coords)[:-1]],o)
    for h in g.interiors:
      if Polygon(h).area>2e5:enc([(round(x/2),round(z/2)) for x,z in list(h.coords)[:-1]],o)
  return ''.join(o)
WU=unary_union(water).buffer(3).buffer(-3).simplify(3);WU=[g for g in (WU.geoms if hasattr(WU,'geoms') else [WU]) if g.area>2500]
def EL(L,tol,mn):
  m=linemerge(L);m=list(m.geoms) if hasattr(m,'geoms') else [m];o=[]
  for q in m:
    if q.length<mn:continue
    enc([(round(x/2),round(z/2)) for x,z in q.simplify(tol).coords],o)
  return ''.join(o)
SN={'JR難波':'JR난바','日本橋':'닛폰바시','近鉄日本橋':'긴테쓰닛폰바시','なんば':'난바','恵美須町':'에비스초','西大橋':'니시오하시','大国町':'다이코쿠초','長堀橋':'나가호리바시','心斎橋':'신사이바시','四ツ橋':'요쓰바시','今宮':'이마미야','大阪難波':'오사카난바','今宮戎':'이마미야에비스','難波':'난카이 난바','祇園四条':'기온시조','京都河原町':'교토가와라마치','大阪城公園':'오사카조코엔','谷町四丁目':'다니마치욘초메','天満橋':'덴마바시','森ノ宮':'모리노미야','ユニバーサルシティ':'유니버설시티','桜島':'사쿠라지마','新今宮':'신이마미야','天王寺':'덴노지','動物園前':'도부쓰엔마에','西九条':'니시쿠조','弁天町':'벤텐초','大正':'다이쇼','芦原橋':'아시하라바시','京橋':'교바시','大阪':'오사카','梅田':'우메다','東梅田':'히가시우메다','西梅田':'니시우메다','北新地':'기타신치','淀屋橋':'요도야바시','北浜':'기타하마','本町':'혼마치','堺筋本町':'사카이스지혼마치','京都':'교토','東福寺':'도후쿠지','稲荷':'이나리','伏見稲荷':'후시미이나리','清水五条':'기요미즈고조','七条':'시치조','三条':'산조','関西空港':'간사이공항','神戸空港':'고베공항','奈良':'나라','近鉄奈良':'긴테쓰나라','鶴橋':'쓰루하시','玉造':'다마쓰쿠리','桃谷':'모모다니','寺田町':'데라다초','大阪ビジネスパーク':'오사카비즈니스파크','桜川':'사쿠라가와','汐見橋':'시오미바시','萩ノ茶屋':'하기노차야','天下茶屋':'덴가차야','岸里玉出':'기시노사토타마데','三ノ宮':'산노미야','五条':'고조','四条':'시조','烏丸':'가라스마','九条':'구조'}
st=[]
for k,v in ST.items():
  # 같은 이름이라도 400m 넘게 떨어지면 따로
  G=[]
  for x,z,o in v:
    for g in G:
      if math.hypot(g[0]/g[2]-x,g[1]/g[2]-z)<400:g[0]+=x;g[1]+=z;g[2]+=1;break
    else:G.append([x,z,1])
  for g in G:st.append([SN.get(k) or KO.get(k) or k,round(g[0]/g[2]),round(g[1]/g[2]),1 if k in SN else 0,k])
B=dict(t=T,sea=E(SEA),mt=E(MT),w=E(WU),r0=EL(big[0],3,40),r1=EL(big[1],3,40),r2=EL(big[2],3,60),l=EL(rails,2.5,80),st=st,bb=[[a,*map(round,b)] for a,*b in bb],tiles=[f'{k[0]}_{k[1]}' for _,k in sizes])
s=json.dumps(B,ensure_ascii=False,separators=(',',':'));open(OUT+'base.json','w').write(s);print('바탕',len(s.encode())//1024,'KB',{k:len(v) for k,v in B.items() if hasattr(v,'__len__')})
