# 지도 강조에 쓰는 건물만 추려서 저장 (원본 hl_b.pkl 은 50MB): /tmp/hl_b.pkl → /tmp/hl_b_s.pkl
import pickle,json
from shapely.geometry import Point
from shapely.strtree import STRtree
B=pickle.load(open('/tmp/hl_b.pkl','rb'));P=json.load(open('plans43.json'))['N'];D='/home/claude/osaka-trip/plan/data/';pts=set()
for q in P.values():
  for v in q['places'].values():pts.add((v[0],v[1]))
for v in json.load(open('st44.json'))['p']:
  if v.get('xz'):pts.add(tuple(v['xz']))
for x in json.load(open(D+'guide.json'))['in']:
  for v in x['v']:pts.add((v['x'],v['z']))
for v in json.load(open(D+'routes.json'))['S'].values():pts.add((v[0],v[1]))
for v in json.load(open('pl3.json')).values():
  if v:pts.add((v[0],v[1]))
T=STRtree([b[0] for b in B]);S=set()
for p in pts:S|=set(int(i) for i in T.query(Point(p).buffer(550)))
R=[B[i] for i in sorted(S)];pickle.dump(R,open('/tmp/hl_b_s.pkl','wb'));print(len(B),'→',len(R))
