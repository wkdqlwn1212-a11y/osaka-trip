# 바탕 지도의 물 모양: 물 안의 땅(섬)이 물로 칠해지던 것 고치기. 섬 고리를 바깥 고리에 이어 한 줄로 만들어요 (12/31)
#   앱은 고리를 2.5km 칸으로 나눠 그려서, 바깥 고리와 섬 고리가 다른 칸에 들어가면 섬이 안 뚫렸어요 (미나토구 · 다이쇼구가 바다처럼 보임)
import json,glob,math
from shapely.geometry import Polygon
from shapely.strtree import STRtree
import shape as SP
from atlas import enc
def fix(s):
  R=[p for p in SP.geo(s,1) if len(p)>2];P=[Polygon(p).buffer(0) for p in R];T=STRtree(P);par={};dep={}
  for i,p in enumerate(P):
    if p.is_empty:dep[i]=0;continue
    c=p.representative_point();C=[int(j) for j in T.query(c) if j!=i and P[j].area>p.area and P[j].contains(c) and Polygon(R[j]).buffer(.6).contains(p)];dep[i]=len(C)
    if C:par[i]=min(C,key=lambda j:P[j].area)
  H=[i for i in par if dep[i]%2==1]
  if not H:return s,0
  O={i:list(r) for i,r in enumerate(R)}
  def sa(r):return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))
  for h in sorted(H,key=lambda i:-P[i].area):
    o=O[par[h]];q=O[h];q=q[:-1] if q[0]==q[-1] else q;o=o[:-1] if o[0]==o[-1] else o
    if (sa(o)>0)==(sa(q)>0):q=q[::-1]   # 안팎 도는 방향을 반대로: 어느 칠하기 규칙에서도 뚫려요
    m=min(((a[0]-b[0])**2+(a[1]-b[1])**2,i,j) for i,a in enumerate(o) for j,b in enumerate(q));_,i,j=m
    O[par[h]]=o[:i+1]+q[j:]+q[:j+1]+o[i:];del O[h]
  a=[]
  for r in O.values():
    a.append(len(r));x=z=0
    for p in r:u,v=round(p[0]),round(p[1]);a+=[u-x,v-z];x,z=u,v
  return enc(a),len(H)
if __name__=='__main__':
  f=SP.M2+'base.json';b=json.load(open(f));b['w'],n=fix(b['w']);json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'));print('바탕',n)
  for f in sorted(glob.glob(SP.M2+'m*.json')):
    j=json.load(open(f))
    if j.get('w'):
      j['w'],n=fix(j['w'])
      if n:json.dump(j,open(f,'w'),ensure_ascii=False,separators=(',',':'));print(f.split('/')[-1],n)
