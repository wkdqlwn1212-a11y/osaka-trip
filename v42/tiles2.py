# 2D 지도 타일: OSM(2026-12-22, Overpass) + 3D 앱 자료
import json,glob,math,re,os,gzip,sys,base64,subprocess
import numpy as np
from collections import defaultdict,Counter
from shapely.geometry import LineString,Polygon,box,Point,MultiPolygon
from shapely.ops import unary_union,linemerge,polygonize
from shapely.strtree import STRtree
from shapely.prepared import prep
sys.path.insert(0,'/home/claude/v42');import kona
D='/home/claude/osaka-trip/plan/data/';OUT=D+'m2/';os.makedirs(OUT,exist_ok=True)
for f in glob.glob(OUT+'*.json'):os.remove(f)
T=1000
AR=['namba','usj','umeda','castle','hotel','higashiyama','kyotost','inari','kix','ukb','nara']
CL={0:0,1:0,2:1,3:1,4:2,5:3,6:3,7:3,8:4,9:5,10:6,11:6,12:7,13:6,14:0,15:1,16:2,17:1}
HC={'motorway':0,'trunk':1,'motorway_link':0,'trunk_link':1,'primary':1,'secondary':1,'primary_link':1,'secondary_link':1,'tertiary':2,'tertiary_link':2,'unclassified':3,'residential':3,'living_street':3,'road':3,'pedestrian':4,'service':5,'footway':6,'path':6,'cycleway':6,'track':6,'bridleway':6,'corridor':8,'steps':7}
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
# ---------- OSM 읽기
B=[];BM=[];R=[];RN=defaultdict(list);W=[];G=[];L0=[];L1=[];P=[];SIG=[];BEN=[];BIN=[];seen=set();boxes=[]
AMF={'restaurant','cafe','bar','pub','fast_food','ice_cream','food_court','biergarten'}
def poi(t,x,z):
  nm=t.get('name') or t.get('brand') or '';am=t.get('amenity');sh=t.get('shop');to=t.get('tourism');c=k=None
  if am=='toilets':c,k,nm='T','toilets',nm or '화장실'
  elif am=='bench':BEN.append((x,z));return
  elif am=='waste_basket' or am=='recycling' and not nm:BIN.append((x,z)) if am=='waste_basket' else None;return
  elif am in('luggage_locker','lockers') or sh=='luggage_locker':c,k,nm='L','locker',nm or '물품보관함'
  elif t.get('railway') in('subway_entrance','train_station_entrance'):c,k,nm='X','exit',t.get('ref') or t.get('name') or ''
  elif t.get('highway')=='elevator':c,k,nm='V','elevator','엘리베이터'
  elif t.get('highway')=='traffic_signals':SIG.append((x,z));return
  elif t.get('highway')=='bus_stop':c,k='B','bus'
  elif am=='taxi':c,k,nm='C','taxi',nm or '택시 타는 곳'
  elif am in AMF:c,k='f',(t.get('cuisine') or am).split(';')[0]
  elif sh and sh not in('vacant','no'):c,k='s',sh
  elif am=='atm':c,k,nm='b','atm',nm or t.get('operator') or 'ATM'
  elif am in('bank','post_office','bureau_de_change'):c,k='b',am
  elif am in('pharmacy','hospital','clinic','doctors'):c,k='m',am
  elif am=='police':c,k='p','police'
  elif am=='place_of_worship':c,k='w',t.get('religion') or 'worship'
  elif am in('theatre','cinema','karaoke_box','nightclub','arts_centre','events_venue','public_bath') or t.get('leisure') in('amusement_arcade','bowling_alley','escape_game','sports_centre','stadium'):c,k='e',am or t.get('leisure')
  elif to in('hotel','hostel','guest_house','motel','apartment'):c,k='h',to
  elif to in('attraction','museum','viewpoint','gallery','theme_park','zoo','aquarium') or t.get('attraction'):c,k='t',to or 'attraction'
  elif to=='information' and t.get('information')=='office':c,k='i','information'
  elif t.get('historic') and nm:c,k='t','historic'
  elif t.get('leisure') in('park','garden') and nm:c,k='g','park'
  elif t.get('railway') in('station','halt') and nm:STN.append((nm,x,z,t.get('operator') or '',t.get('name:ko') or ''));return
  if not c or (not nm and c not in 'X'):return
  lv=t.get('level') or '';m=re.match(r'^-?\d+',lv);f0=f1=None
  if m:
    a=[int(v) for v in re.findall(r'-?\d+',lv.replace('-',' -') if re.match(r'^\d+-\d+$',lv) is None else lv.replace('-',' '))]
    if a:f0,f1=min(a),max(a);f0=f0+1 if f0>=0 else f0;f1=f1+1 if f1>=0 else f1
  P.append([x,z,c,nm.strip(),t.get('name:ko') or '',k,(t.get('opening_hours') or '')[:60],f0,f1,t.get('name:en') or ''])
STN=[]
for f in sorted(glob.glob('ov/os_*.gz')+glob.glob('ov/ky_*.gz')):
  for e in json.loads(gzip.open(f).read())['elements']:
    id_=(e['type'],e['id'])
    if id_ in seen:continue
    seen.add(id_);t=e.get('tags') or {};ty=e['type']
    if ty=='node':x,z=XZ(e['lat'],e['lon']);poi(t,x,z);continue
    pts=geo(e) if ty=='way' else []
    if ty=='way' and len(pts)<2:continue
    if 'building' in t and t['building']!='no':
      Q=[Polygon(pts)] if ty=='way' and len(pts)>3 else rings(e) if ty=='relation' else []
      try:h=float(re.sub('[^0-9.]','',t.get('height','')) or 0)
      except:h=0
      try:h=h or float((t.get('building:levels') or '0').split(';')[0])*3.3+(1 if t.get('building:levels') else 0)
      except:pass
      for q in Q:
        q=q if q.is_valid else q.buffer(0)
        if q.is_empty or q.area<6:continue
        for s in (q.geoms if hasattr(q,'geoms') else [q]):B.append((s,h,t.get('building'),t.get('name'),t.get('name:ko') or '',t.get('building:levels') or ''))
    hw=t.get('highway')
    if hw in HC and ty=='way':
      c=HC[hw]
      if t.get('area')=='yes':
        if len(pts)>3 and c in(4,6):G.append((Polygon(pts).buffer(0),3))
      else:
        lay=t.get('layer') or t.get('level') or '0'
        ug=(t.get('tunnel') in('yes','building_passage') and str(lay).startswith('-')) or t.get('indoor') in('yes','corridor') or (c in(4,6,7) and str(lay).startswith('-'))
        if ug and c in(4,6,8):c=8
        elif ug and c==7:c=8
        if t.get('footway')=='crossing' or t.get('path')=='crossing':c=9
        if c<3 and t.get('tunnel')=='yes':c=c
        R.append((LineString(pts),c));n=t.get('name')
        if n and c in(1,2,3,4):RN[(n,t.get('name:ko') or '',c)].append(LineString(pts))
    rw=t.get('railway')
    if rw in('rail','subway','light_rail','tram','monorail','narrow_gauge') and ty=='way':
      (L1 if rw=='subway' or t.get('tunnel')=='yes' else L0).append(LineString(pts))
    if rw=='platform' and ty=='way' and len(pts)>3 and pts[0]==pts[-1]:G.append((Polygon(pts).buffer(0),4))
    if t.get('natural')=='water' or t.get('waterway')=='riverbank':
      for q in ([Polygon(pts)] if ty=='way' and len(pts)>3 else rings(e)):W.append(q.buffer(0))
    elif 'building' not in t and (t.get('leisure') in('park','garden','pitch','playground') or t.get('landuse') in('grass','forest','cemetery','recreation_ground','village_green','religious') or t.get('natural') in('wood','scrub')):
      cl=1 if t.get('natural') or t.get('landuse')=='forest' else 5 if t.get('landuse')=='religious' else 2
      for q in ([Polygon(pts)] if ty=='way' and len(pts)>3 else rings(e)):G.append((q.buffer(0),cl))
    if pts or ty=='relation':
      c=e.get('bounds');
      if pts and pts[0]==pts[-1] and len(pts)>3:
        q=Polygon(pts);x,z=(q.representative_point().coords[0] if q.is_valid else pts[0])
      elif c:x,z=XZ((c['minlat']+c['maxlat'])/2,(c['minlon']+c['maxlon'])/2)
      else:x,z=pts[0]
      poi(t,x,z)
print('OSM 건물',len(B),'길',len(R),'물',len(W),'녹지',len(G),'철길',len(L0),len(L1),'장소',len(P),'신호',len(SIG),'벤치',len(BEN),'쓰레기통',len(BIN),'역',len(STN),flush=True)
def bx(la0,la1,lo0,lo1):
  a=XZ(la1,lo0);b=XZ(la0,lo1);return box(a[0],a[1],b[0],b[1])
BOX=[bx(34.625,34.715,135.415,135.555),bx(34.955,35.020,135.742,135.802)]
def inbox(x,z):
  p=Point(x,z);return any(b.contains(p) for b in BOX)
TREE=STRtree([b[0] for b in B]);NO=len(B)
# ---------- 3D 앱 자료로 빈 곳 메우기
fs=[D+k+'.json' for k in AR]+sorted(glob.glob(D+'cr/*.json'));sb=set();add=0;outR=[];hm=[]
for f in fs:
  j=json.load(open(f));cx,cz=j['c']
  for b in j['b']:
    n=b[1]&4095
    if n<3:continue
    p=[(cx+b[2+i*2]/2,cz+b[3+i*2]/2) for i in range(n)];k=(round(p[0][0]),round(p[0][1]),round(p[n//2][0]),round(p[n//2][1]))
    if k in sb:continue
    sb.add(k);x=sum(q[0] for q in p)/n;z=sum(q[1] for q in p)/n;q=Polygon(p)
    if not q.is_valid:q=q.buffer(0)
    if q.is_empty:continue
    if hasattr(q,'geoms'):q=max(q.geoms,key=lambda g:g.area)
    if inbox(x,z):
      hit=[i for i in TREE.query(q) if B[i][0].intersection(q).area>.25*min(q.area,B[i][0].area)]
      if hit:
        for i in hit:
          if not B[i][1]:hm.append((i,b[0]/10))
        continue
    B.append((q,b[0]/10,'',None,'',''));add+=1
  for r in j['r']:
    n=r[1]
    if n<2:continue
    l=LineString([(cx+r[2+i*2]/2,cz+r[3+i*2]/2) for i in range(n)]);outR.append((l,CL.get(r[0],5)))
  for g in j['g']:
    if g[0] not in(1,2) or g[1]<3:continue
    q=Polygon([(cx+g[2+i*2]/2,cz+g[3+i*2]/2) for i in range(g[1])]).buffer(0)
    if q.is_empty or any(b.contains(q.representative_point()) for b in BOX):continue
    (W.append(q) if g[0]==1 else G.append((q,2)))
  for r in j['rl']:
    if r[1]<2:continue
    l=LineString([(cx+r[2+i*2]/2,cz+r[3+i*2]/2) for i in range(r[1])])
    for b in BOX:l=l.difference(b)
    for q in (l.geoms if hasattr(l,'geoms') else [l]):
      if q.geom_type=='LineString' and q.length>2:L0.append(q)
  for p in j['p']:
    if p[3]:P.append([p[0],p[1],p[2],p[3],p[4] or '',p[6],p[7] or '',p[10],p[11],p[5] or '',1])
  for p in j.get('px',[]):
    if not p[2] or p[5]=='o' and p[6]!='police' or p[5]=='l' or p[6] in('social_facility','community_centre','information','love_hotel','apartment','dentist','alternative','laboratory','rehabilitation','blood_donation'):continue
    P.append([p[0],p[1],'p' if p[6]=='police' else p[5],p[2],p[3] or '',p[6],'',p[7],p[8],p[4] or '',1])
for i,h in hm:
  if not B[i][1]:B[i]=(B[i][0],h)+B[i][2:]
for l,c in outR:
  for b in BOX:
    if l.intersects(b):l=l.difference(b)
  for q in (l.geoms if hasattr(l,'geoms') else [l]):
    if q.geom_type=='LineString' and q.length>1:R.append((q,c))
# 천수각 건물(지도 자료에 면이 없음)
B.append((Polygon([(2354,-1957),(2387,-1959),(2389,-1923),(2356,-1921)]),55,'castle',None,'',''))
print('3D에서 더한 건물',add,'합',len(B),flush=True)
# 같은 가게 합치기
FL=json.load(open(D+'floors.json'))['p']
for q in FL:
  x,z=XZ(q[0],q[1]);P.append([x,z,{'food':'f','shop':'s'}.get(q[5],q[5] if len(q[5])==1 else 's'),q[2],'',q[6] or '',q[7] or '',q[3],q[4],q[8] if len(q)>8 else '',1])
U={};PP=[]
for p in P:
  nk=re.sub(r'\s','',p[3]).lower();hit=None
  for dx in(-1,0,1):
    for dz in(-1,0,1):
      for q in U.get((nk,round(p[0]/25)+dx,round(p[1]/25)+dz),[]):
        if math.hypot(q[0]-p[0],q[1]-p[1])<28 and q[2]==p[2]:hit=q
  if hit:
    if hit[7] is None and p[7] is not None:hit[7],hit[8]=p[7],p[8]
    if not hit[4] and p[4]:hit[4]=p[4]
    if not hit[6] and p[6]:hit[6]=p[6]
    continue
  U.setdefault((nk,round(p[0]/25),round(p[1]/25)),[]).append(p);PP.append(p)
P=PP;print('장소',len(P),Counter(p[2] for p in P),flush=True)
# 이름 한글
need=sorted({p[3] for p in P if not p[4]}|{b[3] for b in B if b[3] and not b[4]}|{k[0] for k in RN if not k[1]}|{s[0] for s in STN if not s[4]})
EN={}
for p in P:
  if p[9] and p[3] not in EN:EN[p[3]]=p[9]
KO=kona.conv(need,EN);json.dump(KO,open('/home/claude/v42/ko.json','w'),ensure_ascii=False)
ko=lambda ja,k='':(kona.OV.get(kona.norm(ja)) or k or KO.get(ja) or ja).split(';')[0]
# 건물 종류: 가게가 있는 건물은 상점 색
TREE=STRtree([b[0] for b in B]);cnt=Counter()
PT=[Point(p[0],p[1]) for p in P if p[2] in 'fse'];q=TREE.query(PT,predicate='intersects')
for i in q[1]:cnt[int(i)]+=1
wo=set(int(i) for i in TREE.query([Point(p[0],p[1]) for p in P if p[2]=='w'],predicate='intersects')[1]);ho=set(int(i) for i in TREE.query([Point(p[0],p[1]) for p in P if p[2]=='h'],predicate='intersects')[1])
TY={'castle':2,'temple':2,'shrine':2,'church':2,'hotel':3,'train_station':4,'retail':1,'commercial':1,'supermarket':1,'department_store':1,'roof':5,'canopy':5}
tb=defaultdict(list);tn=defaultdict(list)
for i,b in enumerate(B):
  g=b[0];c=TY.get(b[2],0)
  if i in wo:c=2
  elif i in ho and c!=1:c=3
  elif cnt[i]>=1 and c==0:c=1
  x,z=g.centroid.x,g.centroid.y;tb[key(x,z)].append((g,b[1],c))
  if b[3] and g.area>90:
    rp=g.representative_point();tn[key(rp.x,rp.y)].append([rp.x,rp.y,ko(b[3],b[4]),b[3],round(math.sqrt(g.area)),c,b[5]])
tr=defaultdict(lambda:defaultdict(list));tw=defaultdict(list);tg=defaultdict(list);tl=defaultdict(list);tu=defaultdict(list);tp=defaultdict(list);ts=defaultdict(list);tq=defaultdict(list);tx=defaultdict(list)
for l,c in R:
  for k in cells(l.bounds):
    for q in clip(l,*k):
      if q.geom_type=='LineString' and q.length>1:tr[k][c].append(q)
for q0 in W:
  for k in cells(q0.bounds):
    for q in clip(q0,*k):
      if q.geom_type=='Polygon' and q.area>8:tw[k].append(q)
for q0,c in G:
  if q0.is_empty:continue
  for k in cells(q0.bounds):
    for q in clip(q0,*k):
      if q.geom_type=='Polygon' and q.area>10:tg[k].append((q,c))
for S_,D_ in((L0,tl),(L1,tu)):
  for l in S_:
    for k in cells(l.bounds):
      for q in clip(l,*k):
        if q.geom_type=='LineString' and q.length>1:D_[k].append(q)
for p in P:tp[key(p[0],p[1])].append(p)
sg=[]
for x,z in SIG:
  if any(math.hypot(x-a,z-b)<14 for a,b in sg[-60:]):continue
  sg.append((x,z));ts[key(x,z)].append((x,z,0))
for x,z in BEN:ts[key(x,z)].append((x,z,1))
for x,z in BIN:ts[key(x,z)].append((x,z,2))
# 길 이름표
for (n,k_,c),LS in RN.items():
  m=linemerge(LS);m=list(m.geoms) if hasattr(m,'geoms') else [m]
  for q in m:
    if q.length<60:continue
    s=max(1,int(q.length//260))
    for i in range(s):
      d=q.length*(i+.5)/s;a=q.interpolate(d-6);b=q.interpolate(d+6);o=q.interpolate(d);an=round(math.degrees(math.atan2(b.y-a.y,b.x-a.x)));an=(an+90)%180-90
      tx[key(o.x,o.y)].append([o.x,o.y,ko(n,k_),an,c])
idx=[];n=tot=0;sizes=[];SHW={}
for k in sorted(set(tb)|set(tr)|set(tp)|set(tl)):
  if len(tb[k])<4 and len(tr[k])<1 and not tp[k]:continue
  ox,oz=k[0]*T,k[1]*T;I=lambda C:[(round((x-ox)*2),round((z-oz)*2)) for x,z in C]
  def pt(C,o,ring=False):
    C=I(C);r=[C[0]]
    for p in C[1:]:
      if p!=r[-1]:r.append(p)
    if ring and len(r)>1 and r[0]==r[-1]:r.pop()
    enc(r,o)
  J={};o=[]
  for g,h,c in tb[k]:
    g=g.simplify(.3) if len(g.exterior.coords)>12 else g
    if g.is_empty or not hasattr(g,'exterior'):continue
    vi(o,min(127,round(h/2))*8+c);pt(g.exterior.coords,o,True)
  if o:J['b']=''.join(o)
  rr={}
  for c,Ls in tr[k].items():
    m=linemerge(Ls) if len(Ls)>1 else Ls[0];m=list(m.geoms) if hasattr(m,'geoms') else [m];o=[]
    for q in m:pt(q.simplify(.35).coords,o)
    rr[c]=''.join(o)
  if rr:J['r']=rr
  for nm,Dd in(('w',tw),):
    if Dd[k]:
      o=[]
      for q in Dd[k]:pt(q.simplify(.4).exterior.coords,o,True)
      J[nm]=''.join(o)
  if tg[k]:
    o=[]
    for q,c in sorted(tg[k],key=lambda a:-a[0].area):
      q=q.simplify(.4)
      if q.geom_type=='Polygon' and not q.is_empty:vi(o,c);pt(q.exterior.coords,o,True)
    J['g']=''.join(o)
  for nm,Dd in(('l',tl),('u',tu)):
    if Dd[k]:
      m=linemerge(Dd[k]) if len(Dd[k])>1 else Dd[k][0];m=list(m.geoms) if hasattr(m,'geoms') else [m];o=[]
      for q in m:pt(q.simplify(.4).coords,o)
      J[nm]=''.join(o)
  if ts[k]:J['s']=[[round(x-ox),round(z-oz),c] for x,z,c in ts[k]]
  if tn[k]:J['n']=[[round(a[0]-ox),round(a[1]-oz),a[2][:26],a[3][:40] if a[3]!=a[2] else '',a[4],a[5]] for a in tn[k]]
  if tx[k]:J['x']=[[round(a[0]-ox),round(a[1]-oz),a[2],a[3],a[4]] for a in tx[k]]
  if tp[k]:
    J['p']=[]
    for p in tp[k]:
      nm=ko(p[3],p[4])[:30];ja=p[3][:44] if p[3]!=nm else '';r=[round(p[0]-ox,1),round(p[1]-oz,1),p[2],nm,ja,p[5],p[6]]
      if p[7] is not None:r+=[p[7],p[8]]
      J['p'].append(r)
      if p[2] in 'fsteghwbmpiL' and nm:idx.append([nm,ja,round(p[0]),round(p[1]),p[2],p[5]])
  s=json.dumps(J,ensure_ascii=False,separators=(',',':'));open(f'{OUT}{k[0]}_{k[1]}.json','w').write(s);n+=1;tot+=len(s.encode());sizes.append((len(s.encode()),k))
json.dump(idx,open(OUT+'idx.json','w'),ensure_ascii=False,separators=(',',':'))
print('타일',n,'합',tot//1024,'KB','큰 것',sorted(sizes)[-5:],'찾기',len(idx),os.path.getsize(OUT+'idx.json')//1024,'KB',flush=True)
json.dump(dict(tiles=[f'{k[0]}_{k[1]}' for _,k in sizes],stn=STN),open('/home/claude/v42/tl.json','w'),ensure_ascii=False)
