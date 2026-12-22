# OSM 가게 이름 · 번지 → 우리 지도 좌표
import gzip,json,glob,re,pickle,os
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
def load():
  if os.path.exists('/tmp/poi.pkl'):return pickle.load(open('/tmp/poi.pkl','rb'))
  N=[];B=[];seen=set()
  for f in sorted(glob.glob('ov/os_*.json.gz')):
    for e in json.loads(gzip.open(f).read())['elements']:
      k=(e['type'],e['id'])
      if k in seen:continue
      seen.add(k);t=e.get('tags') or {}
      if 'lat' in e:la,lo=e['lat'],e['lon']
      elif 'center' in e:la,lo=e['center']['lat'],e['center']['lon']
      elif 'bounds' in e:b=e['bounds'];la,lo=(b['minlat']+b['maxlat'])/2,(b['minlon']+b['maxlon'])/2
      elif e.get('geometry'):
        g=[p for p in e['geometry'] if p];la=sum(p['lat'] for p in g)/len(g);lo=sum(p['lon'] for p in g)/len(g)
      else:continue
      x,z=XZ(la,lo)
      if t.get('name') and any(q in t for q in('amenity','shop','tourism','cuisine','building','railway','public_transport')):N.append((t['name'],t.get('name:en') or '',round(x),round(z),t.get('amenity') or t.get('shop') or '',(t.get('addr:quarter') or '')+(t.get('addr:neighbourhood') or ''),t.get('addr:block_number') or '',t.get('addr:housenumber') or ''))
      if t.get('addr:block_number'):B.append(((t.get('addr:quarter') or '')+'/'+(t.get('addr:neighbourhood') or ''),t['addr:block_number'],t.get('addr:housenumber') or '',round(x),round(z)))
  pickle.dump((N,B),open('/tmp/poi.pkl','wb'));return N,B
if __name__=='__main__':
  import sys
  N,B=load();print(len(N),len(B))
  for q in sys.argv[1:]:
    r=[n for n in N if re.search(q,n[0]+' '+n[1],re.I) and -1700<n[2]<1200 and -1200<n[3]<1200]
    print('#',q,r[:6])
