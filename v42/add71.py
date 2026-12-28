# 12/28 저녁집만 가쓰쿠라로 / 1/8 확정안(12/27): 다이코쿠초 → 요도야바시 → 기온시조, 겐닌지 → 점심 → 택시 → 청수사, 저녁은 교토
import json,sys,rt3,turns,math
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('ky_*')
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
A=json.load(open('plans43.json'))['N']['A']['places'];e=lambda k,i:tuple(RW['legs'][k]['p'][i][:2]);pt=lambda k:tuple((A.get(k) or S[k])[:2])
PL=json.load(open('pl3.json'));PL['KATSU']=[24463,-37046,'가쓰쿠라 시조테라마치점'];PL['SHIGURE']=[25574.4,-37147,'점심 후보: 교료리 시구레'];PL['SHI_TX']=[25420,-37085,'히가시오지 큰길(택시)'];PL['KAMO']=[24868,-37024,'가모강 (시조오하시)'];PL.pop('KAWA',0)
json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
GS=pt('GSJ');q=lambda k:tuple(PL[k][:2])
for k,P,en in [('k9_kamo_katsu',[q('KAMO'),q('KATSU')],'가쓰쿠라'),('k9_katsu_gsj',[q('KATSU'),GS],'기온시조역')]:
  r=G.path(P);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
