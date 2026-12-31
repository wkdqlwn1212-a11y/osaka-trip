# 교토 전체 지도의 면(unit): 교토시 11개 구를 큰길 · 강 · 산줄기로 나누고, 시 밖은 시 · 정 · 촌 경계 그대로
# (교토는 동네 경계 자료가 OSM 에 거의 없어서 구 경계 + 큰길로 나눠요. 산속 선은 산줄기를 따라 손으로 찍었어요)
import json,gzip
from collections import defaultdict
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union,polygonize
from tiles2_util import XZ,geo
EL=lambda n:json.loads(gzip.open(f'/home/claude/v42/ov/{n}.json.gz').read())['elements']
def area(e):
  def R(role):
    L=[LineString([XZ(q['lat'],q['lon']) for q in m['geometry'] if q]) for m in e['members'] if m.get('type')=='way' and m.get('role') in role and len(m.get('geometry') or [])>1]
    return unary_union([p.buffer(0) for p in polygonize(unary_union(L))]) if L else Polygon()
  return R(('outer','')).difference(R(('inner',))).buffer(0)
CLIP=box(*XZ(35.834,134.81),*XZ(34.62,136.13))
M={};W={}
for e in EL('kb_adm'):
  t=e['tags'];(M if t['admin_level']=='7' else W)[t['name']]=area(e).intersection(CLIP).buffer(0)
KH=area(EL('kb_kh')[0]).intersection(W['右京区']).buffer(0)
S_=defaultdict(list)
for e in EL('kp_e'):
  p=geo(e)
  if len(p)>1:S_[e['tags']['name']].append(LineString(p))
def street(n,a,b,ns=0,step=45):
  """길 하나를 한 줄로: 왕복 차로는 가운데로 모아요. a~b = 경도(동서 길) 또는 위도(남북 길)"""
  B=defaultdict(list);k=1 if ns else 0
  u,v=sorted((XZ(a,0)[1],XZ(b,0)[1]) if ns else (XZ(0,a)[0],XZ(0,b)[0]))
  for l in S_[n]:
    for i in range(int(l.length//8)+1):
      p=l.interpolate(i*8).coords[0]
      if u<=p[k]<=v:B[round(p[k]/step)].append(p)
  P=[(sum(p[0] for p in q)/len(q),sum(p[1] for p in q)/len(q)) for _,q in sorted(B.items())]
  P=P if (a<b)!=bool(ns) else P[::-1]   # 적은 차례(a → b)대로
  return list(LineString(P).simplify(6).coords)
L=lambda *p:[XZ(*q) for q in p]
def north(P):
  """서 → 동으로 적은 선의 북쪽 전부"""
  return Polygon([(P[0][0]-90000,P[0][1])]+P+[(P[-1][0]+90000,P[-1][1]),(P[-1][0]+90000,-300000),(P[0][0]-90000,-300000)]).buffer(0)
def units():
  U=defaultdict(list)
  H,S=W['東山区'],W['左京区']
  g5=north(street('五条通',135.762,135.7780)+L((34.9946,135.7793),(34.9936,135.7826),(34.9930,135.7862),(34.9922,135.7900),(34.9912,135.7960)))
  y=north(L((34.9987,135.7600),(34.9987,135.7770),(35.0018,135.7771),(35.0028,135.7776),(35.0029,135.7797),(35.0045,135.7802),(35.0046,135.7817),(35.0043,135.7845),(35.0047,135.7890),(35.0050,135.8000)))
  U['1-5']=[H.difference(g5)];U['1-2']=[H.intersection(y)];U['1-1']=[H.intersection(g5).difference(y)]
  # 폰토초: 기야마치도리와 가모가와 사이, 산조 ~ 시조
  kz=street('木屋町通',35.0090,35.0036,1);pt=W['中京区'].intersection(Polygon(kz+[(kz[-1][0]+900,kz[-1][1]),(kz[0][0]+900,kz[0][1])]).buffer(0));U['1-2'].append(pt)
  im=north(street('今出川通',135.7705,135.7970)+L((35.0282,135.7985),(35.0287,135.8030),(35.0291,135.8200),(35.0291,135.8700)))
  mt=street('丸太町通',135.7660,135.7905);sk=street('白川通',35.0172,35.0118,1)
  p14=Polygon([(mt[0][0]-3000,mt[0][1])]+mt+sk+L((35.0110,135.7888),(35.0095,135.7883),(35.0082,135.7876),(35.0060,135.7866),(35.0060,135.7400))).buffer(0)
  U['1-4']=[S.difference(im).intersection(p14)];U['1-3']=[S.difference(im).difference(p14)]
  N_=S.intersection(im)
  la=L((35.0780,135.7400),(35.0800,135.7550),(35.0860,135.7650),(35.0925,135.7790),(35.0945,135.7940),(35.0935,135.8060),(35.0920,135.8160),(35.0830,135.8215),(35.0660,135.8215),(35.0510,135.8180),(35.0440,135.8290),(35.0400,135.8600))
  a61=north(la);U['6-1']=[N_.difference(a61)];R=N_.intersection(a61)
  lc=north(L((35.1480,135.7300),(35.1560,135.7600),(35.1590,135.7800),(35.1590,135.8000),(35.1660,135.8130),(35.1760,135.8280),(35.1800,135.8600)))
  U['6-0|花脊']=[R.intersection(lc)];R=R.difference(lc)
  w=Polygon(L((35.0935,135.8030),(35.1100,135.8030),(35.1300,135.8000),(35.1500,135.8020),(35.1640,135.8100),(35.2500,135.8100),(35.2500,135.7000),(35.0500,135.7000),(35.0500,135.8030)))
  U['6-2']=[R.intersection(w)];U['6-3']=[R.difference(w)]
  k=W['北区'];ld=north(L((35.0640,135.6700),(35.0660,135.6950),(35.0690,135.7150),(35.0790,135.7330),(35.0850,135.7480),(35.0800,135.7580),(35.0760,135.7800)))
  U['3-1']=[k.difference(ld)];U['3-0|雲ケ畑']=[k.intersection(ld)];U['3-2']=[W['上京区']]
  U['4-0|京北']=[KH];n=W['西京区'];le=north(L((35.0040,135.6300),(35.0048,135.6700),(35.0062,135.6800),(35.0085,135.6920)))
  U['4-1']=[W['右京区'].difference(KH),n.intersection(le)];U['4-2']=[n.difference(le)]
  q=W['下京区'];g7=north(street('七条通',135.7190,135.7690));U['2-1']=[W['中京区'].difference(pt)];U['2-2']=[q.intersection(g7)];U['5-1']=[q.difference(g7),W['南区']];U['5-2']=[W['伏見区']];U['5-2|山科区']=[W['山科区']]
  for k,v in OUT.items():
    for m in v.split():U[f'{k}|{m}']=[M[m].difference(M['京都市'])]
  return {k:unary_union(v).buffer(0) for k,v in U.items()}
OUT={'7-1':'宇治市 城陽市 久御山町 宇治田原町','7-2':'八幡市 大山崎町 長岡京市 向日市','7-3':'京田辺市 井手町 精華町 木津川市 和束町 笠置町 南山城村','8-1':'亀岡市','8-2':'南丹市 京丹波町','8-3':'福知山市 綾部市','9-1':'宮津市 与謝野町','9-2':'伊根町 京丹後市','9-3':'舞鶴市'}
KN={'宇治市':'우지','城陽市':'조요','久御山町':'구미야마','宇治田原町':'우지타와라','八幡市':'야와타','大山崎町':'오야마자키','長岡京市':'나가오카쿄','向日市':'무코','京田辺市':'교타나베','井手町':'이데','精華町':'세이카','木津川市':'기즈가와','和束町':'와즈카','笠置町':'가사기','南山城村':'미나미야마시로','亀岡市':'가메오카','南丹市':'난탄','京丹波町':'교탄바','福知山市':'후쿠치야마','綾部市':'아야베','宮津市':'미야즈','与謝野町':'요사노','伊根町':'이네','京丹後市':'교탄고','舞鶴市':'마이즈루','山科区':'야마시나구','京北':'게이호쿠','雲ケ畑':'구모가하타 쪽 산','花脊':'하나세 쪽 산'}
if __name__=='__main__':
  U=units();T=unary_union(list(U.values()));K=unary_union(list(M.values()))
  for k,g in sorted(U.items()):print(k,round(g.area/1e6,1),'km2',len(g.geoms) if hasattr(g,'geoms') else 1)
  print('빠진 곳',round(K.difference(T).area/1e6,2),'겹친 곳',round(sum(g.area for g in U.values())/1e6-T.area/1e6,2))
