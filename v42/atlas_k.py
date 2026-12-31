# 교토 전체 지도: 면 · 선(admk/geo.pkl) + 명소(kyo_t.txt · admk/pos.json) → data/ak.json   (python3 atlas_k.py)
# 다시 만드는 차례: ovk*.py(자료) → kbase.py(바탕) → atlas_gk.py(면) → kyo_d.py(자리) → atlas_k.py
import json,atlas,atlas_d,adk_u,kyo_d
from collections import defaultdict
from shapely.geometry import Point
D='/home/claude/v42/admk/';OUT='/home/claude/osaka-trip/plan/data/ak.json'
XZ=lambda la,lo:[round((lo-135.5)*91553),round(-(la-34.67)*110950)]
LBL={'1':XZ(35.0050,135.7880),'2':XZ(35.0010,135.7500),'3':XZ(35.0480,135.7400),'4':XZ(35.0080,135.6900),'5':XZ(34.9450,135.7600),'6':XZ(35.0750,135.7990),'7':XZ(34.8150,135.8300),'8':XZ(35.2100,135.4300),'9':XZ(35.6000,135.1400)}
DETAIL={'1-1':('kyo','골목마다 가게까지'),'1-2':('kyo','골목마다 가게까지')}
CL={z['k']:(z['c'],z['i']) for z in atlas_d.Z}
def build():
  at,lb,bb,U=atlas.geo(D,adk_u.KN);pos=json.load(open(D+'pos.json'));Z,X=kyo_d.read();zs=[];pages=[];no=[]
  for z in Z:
    S=[];sk=[]
    for s in z['s']:
      k=s['k'];v=[]
      for c,kd,n,ja,d,st,_,_ in s['v']:
        w=pos.get(f'{k}|{n}')
        if not w:no.append((k,n));continue
        v.append(dict(c=c,s=3,k=kd,n=n,d=d,j=ja,w=w[0],st=st))
      e=dict(n=s['n'],t=s['t'],v=v,u=k,l=s['l'],st=s['st'],b=bb[k],lb=lb[k])
      if s['e']:e['e']=s['e']
      if k in DETAIL:e['go']=list(DETAIL[k])
      S.append(e);sk.append(k)
    k0=z['k']+'-0';rest=[f['n'] for f in at['f'] if f['k']==k0];x=[x for x in X if x[0]==k0]
    if x:
      v=[dict(c=c,s=3,k=kd,n=n,d=d,j=ja,w=pos[f'{k0}|{n}'][0],st=st) for _,c,kd,n,ja,d,st,_,_ in x]
      S.append(dict(n='산 너머 북쪽',t=' · '.join(rest),v=v,u=k0,l='산 너머 북쪽',st='',b=bb[k0],lb=lb[k0],xr=1))
    c,i=CL[z['k']];zs.append(dict(k=z['k'],n=z['n'],sh=z['sh'],t=z['t'],c=c,i=i,l=LBL[z['k']],b=[round(f(bb[k][i] for k in sk)) for f,i in((min,0),(min,1),(max,2),(max,3))],rest=rest))
    pages.append(dict(k='k'+z['k'],n=z['n'],ic='map',h=z['t'],s=S,at=1))
  if no:raise SystemExit(f'자리 없는 명소 {no}')
  at['z']=zs;o=dict(at=at,zn=[dict(k='ko',n='교토 전체',ic='map',h='교토를 큰 권역 아홉으로 나눴어요. 지도에서 색을 누르거나 아래에서 골라요.',s=[dict(n=z['n'],t=z['t'],v=[],u=z['k'],l=z['sh'],b=z['b']) for z in zs],at=2)]+pages)
  s=json.dumps(o,ensure_ascii=False,separators=(',',':'));open(OUT,'w',encoding='utf-8').write(s)
  import gzip;print('교토 전체',len(at['f']),'면',sum(len(q['s']) for q in pages),'구역',sum(len(s['v']) for q in pages for s in q['s']),'명소 · 선',len(at['a'])//1024,'KB · 파일',len(s.encode())//1024,'KB, 줄이면',len(gzip.compress(s.encode()))//1024,'KB')
if __name__=='__main__':build()
