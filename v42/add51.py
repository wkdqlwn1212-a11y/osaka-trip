# 1/8: 야사카 신사 → 사료 쓰지리(간식) → 하나미코지, 난바역 → 야키니쿠 미쓰루 → 택시
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));GO=rt3.G('os_*');GK=rt3.G('ky_*');PL=json.load(open('pl3.json'));A=json.load(open('plans43.json'))['N']['A']['places']
PL['MITSURU']=[322,124,'야키니쿠 미쓰루 총본점(도톤보리)'];PL['TSUJIRI']=[25144,-37028,'사료 쓰지리 기온본점(말차 파르페)']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
TX=(322,318)
for G,k,P,e in[(GK,'k8_ysk_tsu',[pt('YSK'),pt('TSUJIRI')],'사료 쓰지리 기온본점'),(GK,'k8_tsu_hanami',[pt('TSUJIRI'),pt('HANAMI')],'하나미코지 거리'),(GO,'v_nmb_mitsuru',[(28,335),pt('MITSURU')],'야키니쿠 미쓰루'),(GO,'v_mitsuru_tx',[pt('MITSURU'),TX],'센니치마에도리 큰길(택시)')]:
  r=G.path([tuple(q) for q in P]);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
e=tuple(L['v_mitsuru_tx']['p'][-1][:2])
for k,a,b in[('vt_mitsuru_hotel',e,pt('HOTEL'))]:
  r=GO.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o
  print(k,n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔 / 시작에서',round(math.dist(P[0],a)),'끝에서',round(math.dist(P[-1],b)))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
