# 1/7 밤: 메가 돈키 → 세븐일레븐 → 패밀리마트 → 택시
import json,sys,rt3,turns,math
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'))
PL['SEV_N']=[381.3,698.4,'세븐일레븐 난바'];PL['FAM_N']=[474.9,516.4,'패밀리마트 난바']
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
e=lambda k,i:tuple(L[k]['p'][i][:2]);xy=lambda k:tuple(PL[k][:2])
for k,q,en in[('v_mega_n_sev',[e('v_abara_mega_n',-1),xy('SEV_N')],'세븐일레븐'),('v_sev_fam',[xy('SEV_N'),xy('FAM_N')],'패밀리마트')]:
  r=G.path(q);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
def taxi(k,a,b):
  r=G.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o
  print(k,n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔 · 타는 곳까지',round(math.dist(P[0],a)),'m, 내리는 곳에서',round(math.dist(P[-1],b)),'m');return P
P=taxi('vt_fam_n_hotel',xy('FAM_N'),xy('HOTEL') if 'HOTEL' in PL else (-808.9,1816.4));print(P[:4])
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
