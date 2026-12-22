# 우동 · 오코노미야키 빼기: 1/5 숙소 → 히데조(택시) → 로손, 1/7 오사카성 → 농림회관 → 꼼데 → 메이지켄 → 파르코, 호젠지 → 아바라야 → 메가 돈키
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'));A=json.load(open('plans43.json'))['N']['A']['places']
PL['MEIJI']=[203,-297,'메이지켄(오므라이스 · 꼬치튀김)'];PL['ABARA']=[416,565,'아바라야(초밥 · 회)']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
def taxi(k,a,b):
  r=G.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o
  print(k,n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔 / 시작에서',round(math.dist(P[0],a)),'끝에서',round(math.dist(P[-1],b)));return P
taxi('vt_hotel_hidezo',pt('HOTEL'),pt('HIDEZO'))
e=tuple(L['vt_ote_usami']['p'][0][:2]);P=taxi('vt_ote_norin',e,pt('NORIN'))
if math.dist(P[-1],pt('NORIN'))>25:
  r=G.path([tuple(P[-1][:2]),pt('NORIN')]);put('v_tx_norin',r['p'],turns.turns(r['p'],r['w'],G.W,end='농림회관'))
P=taxi('vt_abara_hotel',pt('ABARA'),pt('HOTEL'))
for k,q,en in[('v_cdg_meiji',[pt('CDG'),pt('MEIJI')],'메이지켄'),('v_meiji_parco',[pt('MEIJI'),pt('PARCO')],'신사이바시 파르코'),('v_hozenji_abara',[pt('HOZENJI'),pt('ABARA')],'아바라야'),('v_abara_mega_n',[pt('ABARA'),pt('MEGA_N')],'메가 돈키호테 난바 센니치마에점'),('v_hozenji_hidezo2',[pt('HOZENJI'),pt('HIDEZO')],'스시 히데조')]:
  r=G.path(q);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
L.pop('v_hozenji_hidezo2');RW['legs'].pop('v_hozenji_hidezo2');T.pop('v_hozenji_hidezo2');TN.pop('v_hozenji_hidezo2')
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
