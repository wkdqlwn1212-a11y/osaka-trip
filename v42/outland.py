# 지도 자료(간사이) 바깥의 땅과 바다: 멀리서 볼 때 빈칸이 안 보이게 base.json 에 ol(바깥 땅) · ex(자세한 자료의 네모)를 넣어요.
# base2.py 로 base.json 을 다시 만들었으면 이것도 다시 돌려요. land.json = Natural Earth 1:10m (npm world-atlas land-10m → topojson feature)
import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
from shapely.validation import make_valid
import shapely
F=json.load(open('/home/claude/v42/land.json'));G=[shape(f['geometry']) for f in F['features']] if F['type']=='FeatureCollection' else [shape(F['geometry'])]
B=box(131.2,31.6,139.8,37.9);L=[make_valid(p).intersection(B) for g in G for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.intersects(B)]
EX=[-56764,-45490,44022,38910]
u=shapely.transform(unary_union(L),lambda a:__import__('numpy').column_stack([(a[:,0]-135.5)*91553,-(a[:,1]-34.67)*110950]))
o=u.difference(box(*EX)).simplify(260);P=[p for p in (o.geoms if hasattr(o,'geoms') else [o]) if p.geom_type=='Polygon' and p.area>1.5e6]
A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';s=[]
def v(n):
  n=(-n<<1)-1 if n<0 else n<<1
  while True:
    c=n&31;n>>=5
    if n:c|=32
    s.append(A64[c])
    if not n:break
for p in P:
  c=[(round(x/2),round(y/2)) for x,y in list(p.exterior.coords)[:-1]];v(len(c));x=z=0
  for a,b in c:v(a-x);v(b-z);x,z=a,b
f='/home/claude/osaka-trip/plan/data/m2/base.json';b=json.load(open(f));b['ol']=''.join(s);b['ex']=EX;json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'));print('바깥 땅',len(P),'조각',len(b['ol'])//1024,'KB')
