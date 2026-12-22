# 안쪽 목록 자리 ↔ OSM 이름 자리 비교
import gzip,glob,json,math,re,unicodedata
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
G=json.load(open('/home/claude/osaka-trip/plan/data/guide.json'))
N=[];seen=set()
for f in sorted(glob.glob('ov/os_*.gz')+glob.glob('ov/ky_*.gz')):
  for e in json.loads(gzip.open(f).read())['elements']:
    t=e.get('tags') or {};i=(e['type'],e['id'])
    if i in seen or not (t.get('name') or t.get('brand')):continue
    seen.add(i)
    if t.get('highway') in('footway','pedestrian','residential') :continue
    if e['type']=='node':x,z=XZ(e['lat'],e['lon'])
    elif e.get('geometry'):g=[q for q in e['geometry'] if q];x,z=XZ(sum(q['lat'] for q in g)/len(g),sum(q['lon'] for q in g)/len(g))
    elif e.get('bounds'):b=e['bounds'];x,z=XZ((b['minlat']+b['maxlat'])/2,(b['minlon']+b['maxlon'])/2)
    else:continue
    N.append((' '.join(filter(None,[t.get('name'),t.get('name:en'),t.get('brand'),t.get('name:ja')])),x,z))
no=lambda s:re.sub(r'[\s・･\-’\'（）()。、.]','',unicodedata.normalize('NFKC',s)).lower()
N=[(no(a),a,x,z) for a,x,z in N]
def look(ja,x,z,tag):
  ks=[no(k) for k in re.split(r'[・／/]| (?=\d)|　',ja) if len(no(k))>1]
  k0=no(ja);C=[]
  for a,o,X,Z in N:
    d=math.hypot(X-x,Z-z)
    if d>600:continue
    if k0 in a or (len(a)>2 and a in k0) or any(k in a for k in ks if len(k)>2):C.append((d,o[:34],round(X),round(Z)))
  C.sort();print(tag,ja[:22],(round(x),round(z)),'→',[[round(d)]+c for d,*c in C[:3]] if C else '없음')
for q in G['in']:
  if q.get('fl') or q['z']=='usj':continue
  for v in q['v']:look(v['ja'],v['x'],v['z'],q['k'])
for a in G['eat']:
  for v in a['v']:
    if v.get('xz'):look(v['ja'],*v['xz'],'EAT '+a['z'])
