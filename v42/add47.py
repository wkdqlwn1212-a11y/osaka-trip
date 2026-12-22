# 1/6 점심 파크사이드 그릴 · 저녁 551 포장 → 로손 → 숙소, 1/5 후쿠타로 → 로손
import json,math,sys,rt3,turns,usjnav
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'))
PL['U_PSG']=[-6156,461,'파크사이드 그릴'];PL['H551']=[-5730,178,'551 호라이(시티워크 3층)'];PL['LAW']=[-909,1804,'로손(숙소 옆)']
A=json.load(open('plans42.json'))['N']['A']['places']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t,tol=1.1,r=8):
  P=smooth(P,tol,r);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분',' / '.join(q[2] for q in t))
for a,b,e in[('U_HD','U_PSG','파크사이드 그릴'),('U_PSG','U_VC','빌런콘 미니언 블라스트')]:
  r=usjnav.path(pt(a),pt(b));put(f'v_{a}_{b}'.lower(),r['p'],turns.turns(r['p'],[None]*(len(r['p'])-1),[],end=e),2.0,10)
for a,b,e in[('U_GIFT','H551','551 호라이'),('H551','UCI','역 승강장'),('IMA','LAW','로손'),('LAW','HOTEL','숙소')]:
  r=G.path([pt(a),pt(b)]);put(f'v_{a}_{b}'.lower(),r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
r=G.path([pt('FUKU'),pt('LAW')],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L['vt_fuku_law']=o;RW['legs']['vt_fuku_law']=o
print('vt_fuku_law',n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔 가게까지',round(math.dist(P[-1],pt('LAW'))))
for k in('vt_fuku_hotel',):
  for q in(L,RW['legs'],T,TN):q.pop(k,None)
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
