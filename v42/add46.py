# 1/5 저녁 후쿠타로: 숙소 → 후쿠타로 택시(가게 가까운 큰길에서 내려 걷기), 돌아오는 택시
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*')
H=tuple(S['HOTEL'][:2]);F=(414.3,487.1)
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분',' / '.join(q[2] for q in t))
for k,a,b in[('vt_hotel_fuku',H,F),('vt_fuku_hotel',F,H)]:
  r=G.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o
  print(k,n,'m',round(n/300+5,1),'분 요금',600+100*max(0,-(-(n-1200)//231)),[round(c) for c in P[0]],[round(c) for c in P[-1]],'가게까지',round(math.dist(P[-1] if k.endswith('fuku') else P[0],F)),[[round(c) for c in q] for q in P[::max(1,len(P)//10)]])
for k in('v_hotel_soul','v_soul_hotel','vt_hotel_soul','vt_soul_hotel'):
  for q in(L,RW['legs'],T,TN):q.pop(k,None)
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
