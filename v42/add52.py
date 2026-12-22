# 1/7 점심 다른 선택: 오사카성 오테몬 → 구로몬 시장(산페이) → 택시 → 꼼데가르송
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'));A=json.load(open('plans43.json'))['N']['A']['places']
PL['KUROMON']=[647,440,'구로몬 시장(산페이)']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
e=tuple(L['vt_ote_usami']['p'][0][:2])
def taxi(k,a,b):
  r=G.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o
  print(k,n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔 / 시작에서',round(math.dist(P[0],a)),'끝에서',round(math.dist(P[-1],b)));return P
taxi('vt_ote_kuromon',e,(577,440))
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
c=tuple(L['vt_ote_kuromon']['p'][-1][:2])
r=G.path([c,pt('KUROMON')]);put('v_sakai_kuromon',r['p'],turns.turns(r['p'],r['w'],G.W,end='구로몬 시장 산페이'))
r=G.path([pt('KUROMON'),(577,470)]);put('v_kuromon_sakai',r['p'],turns.turns(r['p'],r['w'],G.W,end='사카이스지 큰길(택시)'))
s=tuple(L['v_kuromon_sakai']['p'][-1][:2])
P=taxi('vt_kuromon_cdg',s,(-18,-640))
r=G.path([tuple(P[-1][:2]),pt('CDG')]);put('v_mido_cdg',r['p'],turns.turns(r['p'],r['w'],G.W,end='꼼데가르송 오사카'))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
