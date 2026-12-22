import json,os
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];n0=n1=0
for k,l in L.items():
  P=l['p'];n0+=len(P)
  if l['m']=='plane' or len(P)<3:n1+=len(P);continue
  usj=k.startswith('v_u_') or -6700<P[0][0]<-5500 and l['m']=='walk'
  raw=cum([p[:2] for p in P])[-1]
  l['p']=smooth(P,*((2.6,15) if usj else (1.1,8) if l['m']=='walk' else (1.6,16) if l['m']=='bus' else (3,70)))
  s=cum(l['p'])[-1];n1+=len(l['p'])
  if l['m']=='walk' and abs(l['len']-raw)<raw*.03+4:l['len']=round(s)
bad=0
for k,t in T.items():
  if k not in L or L[k]['m']!='walk':continue
  P=L[k]['p'];S=cum(P);s0=0
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=round(S[-1]);q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,S,q[3],q[4],s0)
    if not B:bad+=1;continue
    if B[0]>14:bad+=1
    s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
print('점',n0,'→',n1,'어긋남',bad,os.path.getsize(D+'routes.json')//1024,'KB')
