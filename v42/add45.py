# 1/5 저녁 야키니쿠 소울(모토마치 2초메) 길 추가
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*')
H=tuple(S['HOTEL'][:2]);SO=(-331,882)
print('숙소',S['HOTEL'],'직선',round(math.dist(H,SO)))
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분',' / '.join(q[2] for q in t))
for k,a,b,e in[('v_hotel_soul',H,SO,'야키니쿠 소울'),('v_soul_hotel',SO,H,'숙소')]:
  r=G.path([a,b]);t=turns.turns(r['p'],r['w'],G.W,end=e);put(k,r['p'],t)
for k,a,b in[('vt_hotel_soul',H,SO),('vt_soul_hotel',SO,H)]:
  r=G.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o;print(k,n,'m',round(n/300+5,1),'분',[round(c) for c in P[0]],[round(c) for c in P[-1]],[[round(c) for c in q] for q in P[::max(1,len(P)//12)]])
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
