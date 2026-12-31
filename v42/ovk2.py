# 교토 전체 지도 2차 자료: 동쪽 끝 · 북쪽 중간 길 · 이름난 곳 이름과 자리
from ovf import q,grid
from ovk import near
A='area["ISO3166-2"="JP-26"][admin_level=4]->.a;'
def mid(b):
  B='(%.5f,%.5f,%.5f,%.5f)'%b
  return f'''[out:json][timeout:180][maxsize:900000000];(way[highway~"^(secondary|tertiary)$"]{B};way[natural=water]{B};relation[natural=water][type=multipolygon]{B};way[leisure=park]{B};node[place~"^(suburb|quarter|neighbourhood|village|town)$"]{B};);out geom;'''
if __name__=='__main__':
  q('kp_a',f'[out:json][timeout:180][maxsize:900000000];{A}(nwr[tourism][name](area.a);nwr[historic][name](area.a););out center tags;')
  q('kp_b',f'[out:json][timeout:180][maxsize:900000000];{A}(nwr[amenity~"^(place_of_worship|theatre|library|arts_centre|marketplace|cinema|university|public_bath|monastery)$"][name](area.a);nwr[building~"^(temple|shrine|castle|pagoda)$"][name](area.a););out center tags;')
  q('kp_c',f'[out:json][timeout:180][maxsize:900000000];{A}(nwr[leisure~"^(park|garden|nature_reserve|stadium|water_park)$"][name](area.a);nwr[shop~"^(department_store|mall)$"][name](area.a);nwr[natural~"^(peak|beach|cave_entrance|spring|cape|hot_spring|bay)$"][name](area.a);nwr[waterway~"^(waterfall|dam)$"][name](area.a);nwr[railway=station][name](area.a);nwr[man_made~"^(bridge|tower|lighthouse)$"][name](area.a);nwr[place~"^(island|islet|square|locality)$"][name](area.a););out center tags;')
  q('kp_d','[out:json][timeout:180][maxsize:900000000];(nwr[tourism][name](35.03,135.80,35.13,135.90);nwr[historic][name](35.03,135.80,35.13,135.90);nwr[amenity=place_of_worship][name](35.03,135.80,35.13,135.90);nwr[railway=station][name](35.03,135.80,35.13,135.90);nwr[natural=peak][name](35.03,135.80,35.13,135.90););out center tags;')
  q('kp_e',f'[out:json][timeout:180][maxsize:900000000];(way[highway][name~"^(三条通|四条通|五条通|七条通|八条通|九条通|塩小路通|丸太町通|今出川通|北大路通|北山通|御薗橋通|東大路通|白川通|川端通|木屋町通|西木屋町通|先斗町通|八坂通|松原通|団栗通|鞍馬街道|若狭街道|西大路通|堀川通|烏丸通|河原町通|油小路通|高倉通|仁王門通|鹿ケ谷通|神宮道|花見小路通|ねねの道|下河原通|春日通|御蔭通|北白川別当町|山中越|嵐山高雄パークウェイ|きぬかけの路|周山街道|新丸太町通|三条通り|葛野大路通|長慶寺|鴨東通)"](34.93,135.62,35.16,135.86););out geom;')
  for i,j,b in grid(34.65,35.06,135.87,136.10,1,1):q(f'ke_{i}_{j}',near(b))
  for i,j,b in grid(35.055,35.81,134.84,136.10,4,5):q(f'kg_{i}_{j}',mid(b))
  print('DONE')
