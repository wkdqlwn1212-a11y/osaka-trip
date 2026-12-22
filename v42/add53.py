# 예약 없는 일정: 숙소 → 로손, 니넨자카 → 교토 비스트로 → 야사카탑, 야스이 → 가기젠 고다이지점 → 이시베코지. 구로몬 시장 길은 지움
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));GO=rt3.G('os_*');GK=rt3.G('ky_*');PL=json.load(open('pl3.json'));A=json.load(open('plans43.json'))['N']['A']['places']
PL['KBIS']=[25707,-36493,'교토 비스트로(파크 하얏트 1층)'];PL['KAGI']=[25534,-36569,'가기젠 요시후사 고다이지점'];PL.pop('KUROMON',None)
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
for G,k,P,e in[(GO,'v_hotel_law',[pt('HOTEL'),tuple(L['v_law_hotel']['p'][0][:2])],'로손(24시간)'),
 (GK,'k8_ninen_kbis',[pt('NINEN'),pt('KBIS')],'교토 비스트로'),(GK,'k8_kbis_yasakat',[pt('KBIS'),pt('YASAKA_T')],'야사카탑'),
 (GK,'k8_yasui_kagi',[pt('YASUI'),pt('KAGI')],'가기젠 고다이지점'),(GK,'k8_kagi_ishibe',[pt('KAGI'),pt('ISHIBE')],'이시베코지')]:
  r=G.path(P);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
for k in('vt_ote_kuromon','v_sakai_kuromon','v_kuromon_sakai','vt_kuromon_cdg','v_mido_cdg','vt_kuromon_norin'):
  for q in(L,RW['legs'],T,TN):q.pop(k,None)
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
