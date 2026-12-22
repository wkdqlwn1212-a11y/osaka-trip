# 우리가 걷는 길 옆의 가게·시설을 종류별로 모으기 (OSM)
import gzip,json,glob,math,pickle,os,re
from collections import defaultdict,Counter
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
def cat(t):
  s=t.get('shop','');a=t.get('amenity','');n=(t.get('name','')+' '+t.get('brand','')+' '+t.get('name:en',''))
  if s=='convenience' or re.search('セブン-?イレブン|ローソン|ファミリーマート|ミニストップ|デイリーヤマザキ|7-Eleven|LAWSON|FamilyMart',n) and s in('convenience','kiosk',''):return 'cv'
  if re.search('ドン・?キホーテ|Don Quijote',n):return 'dq'
  if s in('chemist','drugstore') or re.search('マツモトキヨシ|ダイコクドラッグ|サンドラッグ|ココカラ|スギ薬局|ツルハ|ウエルシア|キリン堂|コクミン',n):return 'dr'
  if s=='variety_store' or re.search('ダイソー|DAISO|セリア|Seria|キャンドゥ|3COINS|スリーコインズ|Standard Products|FLET',n):return 'v1'
  if s in('supermarket','greengrocer') or re.search('ライフ|業務スーパー|玉出|成城石井|イオン|万代|関西スーパー',n) and s:return 'sm'
  if s in('department_store','mall'):return 'ml'
  if s in('toys','games','anime','gift','stationery','video_games') or re.search('ガチャ|カプセル|ポケモン|サンリオ|ちいかわ|ロフト|LOFT|ハンズ|Hands|アニメイト|ヴィレッジ|キディランド|ジャンプショップ',n):return 'cu'
  if a=='toilets':return 'wc'
  if a in('atm',) :return 'at'
  if a=='bank':return 'bk'
  if a=='bureau_de_change':return 'ex'
  if a in('luggage_locker','lockers') or s=='luggage_locker' or t.get('tourism')=='luggage' or 'locker' in a:return 'lk'
  if a=='pharmacy':return 'ph'
  if a in('hospital','clinic','doctors'):return 'hp'
  if a=='police':return 'pl'
  if a=='post_office':return 'po'
  if s=='bakery':return 'bk2'
  if s=='electronics':return 'el'
  return None
def load():
  f='/tmp/poi44.pkl'
  if os.path.exists(f):return pickle.load(open(f,'rb'))
  o=[];seen=set()
  for g in sorted(glob.glob('ov/*.json.gz')):
    for e in json.loads(gzip.open(g).read())['elements']:
      k=(e['type'],e['id'])
      if k in seen:continue
      seen.add(k);t=e.get('tags') or {};c=cat(t) if t else None
      if not c:continue
      if 'lat' in e:la,lo=e['lat'],e['lon']
      elif 'center' in e:la,lo=e['center']['lat'],e['center']['lon']
      elif 'bounds' in e:b=e['bounds'];la,lo=(b['minlat']+b['maxlat'])/2,(b['minlon']+b['maxlon'])/2
      elif e.get('geometry'):
        q=[p for p in e['geometry'] if p];la=sum(p['lat'] for p in q)/len(q);lo=sum(p['lon'] for p in q)/len(q)
      else:continue
      x,z=XZ(la,lo);o.append(dict(c=c,x=round(x,1),z=round(z,1),n=t.get('name') or t.get('brand') or '',b=t.get('brand') or '',br=t.get('branch') or '',oh=t.get('opening_hours') or '',lv=t.get('level') or '',fee=t.get('fee') or '',wh=t.get('wheelchair') or '',i=e['id']))
  pickle.dump(o,open(f,'wb'));return o
if __name__=='__main__':
  o=load();print(len(o),Counter(q['c'] for q in o))
  xs=[q['x'] for q in o];zs=[q['z'] for q in o];print(min(xs),max(xs),min(zs),max(zs))
  R=json.load(open('/home/claude/osaka-trip/plan/data/routes.json'));L=R['legs'];A=json.load(open('plans43.json'))['N']['A']
  W=[]
  for i,d in enumerate(A['days']):
    for s in d:
      for l in s.get('legs') or []:
        if L.get(l) and L[l]['m']=='walk':W.append((i,s['gid'],l,L[l]['p']))
  def near(x,z):
    b=None
    for w in W:
      P=w[3]
      if min(abs(p[0]-x)+abs(p[1]-z) for p in P[::6]+[P[-1]])>900:continue
      for a,c in zip(P,P[1:]):
        dx,dz=c[0]-a[0],c[1]-a[1];n=dx*dx+dz*dz or 1;t=max(0,min(1,((x-a[0])*dx+(z-a[1])*dz)/n));d=math.hypot(a[0]+dx*t-x,a[1]+dz*t-z)
        if b is None or d<b[0]:b=(d,w[0]+1,w[1])
    return b
  N=defaultdict(list)
  for q in o:
    b=near(q['x'],q['z'])
    if b and b[0]<130:q['d']=round(b[0]);q['day']=b[1];q['g']=b[2];N[q['c']].append(q)
  pickle.dump(dict(N),open('/tmp/near44.pkl','wb'))
  for c,v in N.items():print(c,len(v),Counter((q['day']) for q in v))
  for c in('cv','dq','dr','v1','sm','ml'):
    print('##',c)
    for q in sorted(N[c],key=lambda q:(q['day'],q['g'],q['d'])):
      if q['d']<=(75 if c in('cv','dr') else 130):print(q['day'],q['g'],q['d'],'m',q['n'],q['br'],[round(q['x']),round(q['z'])],q['oh'][:22],q['lv'])
