import urllib.request,urllib.parse,time,os,gzip,json,sys
U='https://overpass.openstreetmap.fr/api/interpreter'
def q(name,ql):
  fn=f'ov/{name}.json.gz'
  if os.path.exists(fn):return
  for a in range(4):
    try:
      t=time.time();r=urllib.request.Request(U,data=urllib.parse.urlencode({'data':ql}).encode(),headers={'User-Agent':'osaka-trip-map/1.0 (personal family trip map)'})
      d=urllib.request.urlopen(r,timeout=240).read();j=json.loads(d)
      if j.get('remark'):print('remark',name,j['remark'][:200],flush=True)
      gzip.open(fn,'wb',5).write(d);print(name,len(d)//1024,'KB',len(j['elements']),round(time.time()-t,1),'s',flush=True);break
    except Exception as e:print('retry',name,repr(e)[:200],flush=True);time.sleep(6*(a+1))
  time.sleep(1)
def det(b):
  B='(%.5f,%.5f,%.5f,%.5f)'%b
  return f'''[out:json][timeout:180][maxsize:900000000];(way[building]{B};relation[building][type=multipolygon]{B};way[highway]{B};way[railway~"^(rail|subway|light_rail|tram|monorail|narrow_gauge|platform)$"]{B};way[natural=water]{B};way[waterway=riverbank]{B};relation[natural=water]{B};way[leisure~"^(park|garden|pitch|playground)$"]{B};relation[leisure=park]{B};way[landuse~"^(grass|forest|cemetery|recreation_ground|village_green|religious)$"]{B};way[natural~"^(wood|scrub)$"]{B};nwr[shop]{B};nwr[amenity]{B};nwr[tourism]{B};nwr[leisure][name]{B};nwr[historic][name]{B};nwr[office][name]{B};nwr[craft][name]{B};node[railway~"^(subway_entrance|station|halt|train_station_entrance)$"]{B};node[highway~"^(elevator|traffic_signals|bus_stop)$"]{B};way[bridge=yes][name]{B};nwr[attraction]{B};);out geom qt;'''
def mid(b):
  B='(%.5f,%.5f,%.5f,%.5f)'%b
  return f'''[out:json][timeout:180][maxsize:900000000];(way[highway~"^(motorway|trunk|primary|secondary|tertiary|motorway_link|trunk_link)$"]{B};way[railway~"^(rail|subway|light_rail|tram|monorail)$"][service!~"."]{B};way[natural=water]{B};way[waterway=riverbank]{B};relation[natural=water]{B};way[leisure=park]{B};relation[leisure=park]{B};node[railway=station]{B};node[place~"^(city|town|suburb|quarter|neighbourhood|village)$"]{B};way[natural=coastline]{B};way[aeroway~"^(runway|terminal|taxiway)$"]{B};);out geom qt;'''
def grid(la0,la1,lo0,lo1,n,m):
  for i in range(n):
    for j in range(m):yield i,j,(la0+(la1-la0)*i/n,lo0+(lo1-lo0)*j/m,la0+(la1-la0)*(i+1)/n,lo0+(lo1-lo0)*(j+1)/m)
if __name__=='__main__':
  for i,j,b in grid(34.625,34.715,135.415,135.555,5,6):q(f'os_{i}_{j}',det(b))
  for i,j,b in grid(34.955,35.020,135.742,135.802,3,3):q(f'ky_{i}_{j}',det(b))
  for i,j,b in grid(34.40,35.06,135.16,135.88,5,5):q(f'md_{i}_{j}',mid(b))
  print('DONE')
