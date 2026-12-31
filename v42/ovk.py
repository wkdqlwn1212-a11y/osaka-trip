# 교토 전체 지도용 OSM 자료 (overpass.openstreetmap.fr, 한 번에 하나씩)
from ovf import q,grid
A='area["ISO3166-2"="JP-26"][admin_level=4]->.a;'
def far(b):
  B='(%.5f,%.5f,%.5f,%.5f)'%b
  return f'''[out:json][timeout:180][maxsize:900000000];(way[highway~"^(motorway|trunk|primary)$"]{B};way[railway=rail][service!~"."]{B};way[natural=coastline]{B};relation[natural=water][type=multipolygon]{B};way[natural=water][name]{B};node[railway=station]{B};node[place~"^(city|town|village|suburb)$"]{B};);out geom;'''
def near(b):
  B='(%.5f,%.5f,%.5f,%.5f)'%b
  return f'''[out:json][timeout:180][maxsize:900000000];(way[highway~"^(motorway|trunk|primary|secondary|tertiary|motorway_link|trunk_link)$"]{B};way[railway~"^(rail|subway|light_rail|tram|monorail|funicular)$"][service!~"."]{B};way[natural=water]{B};relation[natural=water][type=multipolygon]{B};way[leisure=park]{B};node[railway=station]{B};node[place~"^(suburb|quarter|neighbourhood|village|town)$"]{B};);out geom;'''
if __name__=='__main__':
  q('kb_adm',f'[out:json][timeout:180][maxsize:900000000];{A}relation(area.a)[boundary=administrative][admin_level~"^(7|8)$"];out geom;')
  q('kb_cnt','[out:json][timeout:120];area[name="京都市"][admin_level=7]->.a;relation(area.a)[boundary=administrative][admin_level~"^(9|10|11)$"];out tags;')
  for i,j,b in grid(35.05,35.81,134.84,136.10,4,5):q(f'kf_{i}_{j}',far(b))
  for i,j,b in grid(35.055,35.165,135.60,135.90,1,2):q(f'kn_{i}_{j}',near(b))
  print('DONE')
